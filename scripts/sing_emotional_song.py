#!/usr/bin/env python3
"""Generate a deeply emotional, natural-feeling song at 82 BPM (Dm9 - Bbmaj7 - Fmaj7 - Csus4).

Fixes robotic artifacts by:
1. Using intimate, slower-paced Voicebox delivery (speed=0.84) with no raw-waveform np.interp.
2. Skipping double-vocoding (no RVC over WORLD) so human breathiness and consonants stay intact.
3. Applying smooth S-curve melodic contours + delayed natural vibrato only on sustained voiced vowels.
4. Mixing with an 82 BPM warm felt-piano, cello-pad, and soft-pulse arrangement + studio hall reverb.
"""
import os
import json
import subprocess
import urllib.request
from math import gcd

import numpy as np
import pyworld as pw
import soundfile as sf
from pedalboard import Chorus, Compressor, HighpassFilter, LowpassFilter, Pedalboard, Reverb
from scipy.ndimage import gaussian_filter1d
from scipy.signal import resample_poly

BASE = os.path.expanduser("~/.gemini/antigravity/scratch/antigravity-skills")
ASSETS = os.path.join(BASE, "assets")
os.makedirs(ASSETS, exist_ok=True)

SR = 44100
BPM = 82
BEAT_SEC = 60.0 / BPM  # ~0.7317s per beat, ~2.927s per bar (4/4)

# 8-bar emotional ballad in D Minor (Dm9 -> Bbmaj7 -> Fmaj7 -> Csus4)
# Using intimate, breathy Voicebox voices (af_nicole / af_heart) with slow, unhurried phrasing
PHRASES = [
    {
        "text": "I still hear your voice... in the quiet of the rain.",
        "voice": "kokoro:af_nicole",
        "speed": 0.84,
        "notes_hz": [293.66, 329.63, 349.23, 329.63, 293.66],  # D4 E4 F4 E4 D4
        "bar_start": 0.15,
    },
    {
        "text": "Every empty mile... still remembers your name.",
        "voice": "kokoro:af_heart",
        "speed": 0.85,
        "notes_hz": [293.66, 349.23, 392.00, 349.23, 293.66],  # D4 F4 G4 F4 D4
        "bar_start": 2.15,
    },
    {
        "text": "If I close my eyes... I can feel you holding on.",
        "voice": "kokoro:af_nicole",
        "speed": 0.83,
        "notes_hz": [349.23, 392.00, 440.00, 392.00, 349.23],  # F4 G4 A4 G4 F4
        "bar_start": 4.15,
    },
    {
        "text": "Stay a little longer... before the night is gone.",
        "voice": "kokoro:af_heart",
        "speed": 0.80,
        "notes_hz": [329.63, 349.23, 329.63, 293.66, 261.63, 293.66],  # E4 F4 E4 D4 C4 D4
        "bar_start": 6.15,
    },
]


def voicebox_tts(text: str, voice: str, speed: float, out_wav: str):
    req = urllib.request.Request(
        "http://127.0.0.1:17493/v1/audio/speech",
        data=json.dumps(
            {
                "model": "kokoro",
                "voice": voice,
                "input": text,
                "speed": speed,
                "response_format": "wav",
            }
        ).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        with open(out_wav, "wb") as f:
            f.write(resp.read())


def shape_emotional_singing(wav_path: str, notes_hz: list[float]) -> np.ndarray:
    """Apply gentle, natural singing intonation without raw-waveform resampling artifacts."""
    x, sr = sf.read(wav_path, dtype="float64")
    if x.ndim > 1:
        x = x.mean(axis=1)
    if sr != SR:
        g = gcd(SR, sr)
        x = resample_poly(x, SR // g, sr // g)
        sr = SR

    # Trim only dead silence, keep natural breaths
    amp = np.abs(x)
    idx = np.where(amp > 0.006 * np.max(amp))[0]
    if len(idx) > 0:
        x = x[max(0, idx[0] - 1200) : min(len(x), idx[-1] + 2400)]

    # WORLD analysis (5ms frame)
    f0, t = pw.harvest(x, sr, f0_floor=85.0, f0_ceil=550.0, frame_period=5.0)
    sp = pw.cheaptrick(x, f0, t, sr)
    ap = pw.d4c(x, f0, t, sr)

    voiced = f0 > 0
    if np.any(voiced):
        n_frames = len(f0)
        # Smooth S-curve note targets across voiced span
        v_idx = np.where(voiced)[0]
        v_start, v_end = v_idx[0], v_idx[-1]
        note_pos = np.linspace(v_start, v_end, len(notes_hz))
        raw_melody = np.interp(np.arange(n_frames), note_pos, notes_hz)
        # Gaussian smoothing (sigma=14 frames = 70ms) creates natural human portamento/glides
        smooth_melody = gaussian_filter1d(raw_melody, sigma=14.0)

        # Delayed subtle vibrato (5.2 Hz, +/- 12 cents) that blooms gently on sustained notes
        vibrato_depth = 0.007 * np.clip((t - 0.25) / 0.6, 0.0, 1.0)
        vibrato = 1.0 + vibrato_depth * np.sin(2 * np.pi * 5.2 * t)

        # Preserve 35% of natural human pitch micro-inflections so it never sounds autotune-robotic
        speech_f0 = gaussian_filter1d(np.where(voiced, f0, np.median(f0[voiced])), sigma=4.0)
        target_f0 = (0.65 * smooth_melody + 0.35 * np.clip(speech_f0, 140.0, 480.0)) * vibrato
        new_f0 = np.where(voiced, target_f0, 0.0)

        # Slightly boost high-band breathiness (aperiodicity) for emotional warmth
        ap_warm = np.clip(ap * 1.12, 0.0, 0.99)
    else:
        new_f0 = f0
        ap_warm = ap

    y = pw.synthesize(new_f0, sp, ap_warm, sr, frame_period=5.0)

    # Soft fade-in / fade-out (35ms / 80ms) to avoid any click
    fi = min(int(0.035 * sr), len(y))
    fo = min(int(0.080 * sr), len(y))
    y[:fi] *= np.linspace(0.0, 1.0, fi)
    y[-fo:] *= np.linspace(1.0, 0.0, fo)

    peak = np.max(np.abs(y))
    if peak > 0:
        y = y / peak * 0.85
    return y.astype(np.float32)


def build_emotional_backing(total_bars: int = 8) -> np.ndarray:
    """Warm 82 BPM Dm9 - Bbmaj7 - Fmaj7 - Csus4 felt-piano, cello pad, and soft heartbeat kick."""
    bar_sec = 4 * BEAT_SEC
    total_samples = int(total_bars * bar_sec * SR)
    mix = np.zeros(total_samples, dtype=np.float32)

    # Chord voicings (Hz) + warm bass root (Hz)
    chords = [
        ([220.00, 261.63, 329.63, 349.23], 73.42),   # Dm9 (A3, C4, E4, F4) / D2
        ([220.00, 293.66, 349.23, 440.00], 58.27),   # Bbmaj7 (A3, D4, F4, A4) / Bb1
        ([220.00, 261.63, 329.63, 440.00], 87.31),   # Fmaj7 (A3, C4, E4, A4) / F2
        ([196.00, 261.63, 349.23, 392.00], 65.41),   # Csus4 (G3, C4, F4, G4) / C2
    ]

    for bar in range(total_bars):
        freqs, bass_hz = chords[bar % 4]
        s0 = int(bar * bar_sec * SR)
        s1 = int((bar + 1) * bar_sec * SR)
        tb = np.arange(s1 - s0) / SR

        # Lush warm string/pad swell across the bar
        pad_env = np.minimum(tb / 0.45, 1.0) * np.minimum((bar_sec - tb) / 0.35, 1.0)
        pad = np.zeros_like(tb)
        for f in freqs:
            pad += 0.14 * np.sin(2 * np.pi * f * tb) + 0.05 * np.sin(2 * np.pi * (f * 1.003) * tb)
        mix[s0:s1] += (pad * pad_env * 0.40).astype(np.float32)

        # Gentle felt-piano arpeggio on each beat (warm, muted, intimate)
        for beat, f in enumerate(freqs):
            bs = s0 + int(beat * BEAT_SEC * SR)
            plen = min(int(1.6 * BEAT_SEC * SR), total_samples - bs)
            pt = np.arange(plen) / SR
            p_env = np.minimum(pt / 0.015, 1.0) * np.exp(-2.1 * pt)
            piano = (
                0.22 * np.sin(2 * np.pi * f * pt)
                + 0.06 * np.sin(2 * np.pi * 2 * f * pt) * np.exp(-4.0 * pt)
            )
            mix[bs : bs + plen] += (piano * p_env).astype(np.float32)

        # Deep warm bass root
        b_env = np.minimum(tb / 0.08, 1.0) * np.exp(-0.55 * tb)
        bass = 0.32 * np.sin(2 * np.pi * bass_hz * tb) + 0.07 * np.sin(2 * np.pi * 2 * bass_hz * tb)
        mix[s0:s1] += (bass * b_env).astype(np.float32)

        # Heartbeat pulse on beats 0 and 2.5 (lub-dub)
        for beat_pos, amp_k in [(0.0, 0.35), (2.0, 0.28), (2.5, 0.16)]:
            ks = s0 + int(beat_pos * BEAT_SEC * SR)
            klen = min(int(0.25 * SR), total_samples - ks)
            if klen > 0:
                kt = np.arange(klen) / SR
                kf = 45.0 + 55.0 * np.exp(-26.0 * kt)
                kick = amp_k * np.sin(2 * np.pi * np.cumsum(kf) / SR) * np.exp(-11.0 * kt)
                mix[ks : ks + klen] += kick.astype(np.float32)

    # Warm the backing track with gentle low-pass + lush hall reverb
    board = Pedalboard([
        LowpassFilter(cutoff_frequency_hz=4200),
        Reverb(room_size=0.55, damping=0.6, wet_level=0.25, dry_level=0.75),
    ])
    return board(mix, SR).astype(np.float32)


def process_emotional_vocal(vocal: np.ndarray) -> np.ndarray:
    """Studio vocal chain using Spotify Pedalboard: HPF, gentle compression, subtle chorus, hall reverb."""
    board = Pedalboard([
        HighpassFilter(cutoff_frequency_hz=90),
        Compressor(threshold_db=-16, ratio=3.0, attack_ms=12, release_ms=120),
        Chorus(rate_hz=0.8, depth=0.12, centre_delay_ms=7.0, mix=0.12),
        Reverb(room_size=0.48, damping=0.55, wet_level=0.24, dry_level=0.76),
    ])
    out = board(vocal, SR)
    peak = np.max(np.abs(out))
    return (out / peak * 0.88).astype(np.float32) if peak > 0 else out.astype(np.float32)


def main():
    bar_sec = 4 * BEAT_SEC
    total_bars = 8
    total_samples = int((total_bars + 0.75) * bar_sec * SR)  # extra tail for reverb decay
    vocal_track = np.zeros(total_samples, dtype=np.float32)

    print("[*] 1/3 Synthesizing intimate human vocal phrases via Voicebox (af_nicole / af_heart)...")
    for i, ph in enumerate(PHRASES):
        raw_wav = os.path.join(ASSETS, f"_emo_phrase_{i}.wav")
        voicebox_tts(ph["text"], ph["voice"], ph["speed"], raw_wav)
        sung = shape_emotional_singing(raw_wav, ph["notes_hz"])
        start = int(ph["bar_start"] * bar_sec * SR)
        end = min(start + len(sung), total_samples)
        vocal_track[start:end] += sung[: end - start]
        os.remove(raw_wav)

    print("[*] 2/3 Applying studio vocal chain (Pedalboard HPF + Compressor + Chorus + Hall Reverb)...")
    vocal_processed = process_emotional_vocal(vocal_track)
    vocal_stem_path = os.path.join(ASSETS, "emotional_vocal_stem.wav")
    sf.write(vocal_stem_path, vocal_processed, SR, subtype="PCM_24")

    print("[*] 3/3 Mixing over 82 BPM Dm9 felt-piano & warm pad arrangement...")
    backing = build_emotional_backing(total_bars=total_bars)
    if len(backing) < total_samples:
        backing = np.pad(backing, (0, total_samples - len(backing)))

    final_mix = 0.90 * vocal_processed + 0.62 * backing[:total_samples]
    # Gentle 1.5s fade-out at end
    fo = int(1.5 * SR)
    final_mix[-fo:] *= np.linspace(1.0, 0.0, fo)

    peak = np.max(np.abs(final_mix))
    if peak > 0.92:
        final_mix = final_mix / peak * 0.92

    final_wav = os.path.join(ASSETS, "emotional_song.wav")
    sf.write(final_wav, final_mix, SR, subtype="PCM_24")
    print(f"[✓] Emotional song rendered (24-bit / 44.1 kHz): {final_wav}")
    subprocess.run(["open", "-R", final_wav], check=False)


if __name__ == "__main__":
    main()
