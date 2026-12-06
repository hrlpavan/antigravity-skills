#!/usr/bin/env python3
"""Generate a natural, realistic sung song using Voicebox + WORLD melody shaping + RVC v2 + backing mix."""
import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
import glob
import subprocess
import urllib.request
import json
import numpy as np
import soundfile as sf
import pyworld as pw
from scipy.signal import butter, sosfilt, resample_poly
from math import gcd

BASE = os.path.expanduser("~/.gemini/antigravity/scratch/antigravity-skills")
ASSETS = os.path.join(BASE, "assets")
os.makedirs(ASSETS, exist_ok=True)

SR = 44100
BPM = 125
BEAT_SEC = 60.0 / BPM  # 0.48s per beat, 1.92s per bar (4/4)

# 8-bar verse/hook in F# Minor (F#m - D - A - E x2)
# Each phrase is timed to 2 bars (3.84s) with a target melodic pitch contour (Hz)
PHRASES = [
    {
        "text": "Late night glow, city lights are fading slow",
        "voice": "kokoro:af_heart",
        "notes_hz": [293.66, 329.63, 369.99, 329.63, 293.66, 277.18],  # D4 E4 F#4 E4 D4 C#4
        "bar_start": 0,
    },
    {
        "text": "Hold me close, let the quiet rhythm flow",
        "voice": "kokoro:af_heart",
        "notes_hz": [293.66, 329.63, 369.99, 440.00, 369.99, 329.63],  # D4 E4 F#4 A4 F#4 E4
        "bar_start": 2,
    },
    {
        "text": "Every heartbeat writes a melody in gold",
        "voice": "kokoro:af_heart",
        "notes_hz": [369.99, 440.00, 493.88, 440.00, 369.99, 329.63],  # F#4 A4 B4 A4 F#4 E4
        "bar_start": 4,
    },
    {
        "text": "In your arms, never letting go",
        "voice": "kokoro:af_heart",
        "notes_hz": [329.63, 369.99, 329.63, 293.66, 277.18, 293.66],  # E4 F#4 E4 D4 C#4 D4
        "bar_start": 6,
    },
]


def voicebox_tts(text: str, voice: str, out_wav: str):
    req = urllib.request.Request(
        "http://127.0.0.1:17493/v1/audio/speech",
        data=json.dumps(
            {"model": "kokoro", "voice": voice, "input": text, "response_format": "wav"}
        ).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        with open(out_wav, "wb") as f:
            f.write(resp.read())


def shape_singing_melody(wav_path: str, notes_hz: list[float], target_dur_sec: float) -> np.ndarray:
    """Use WORLD vocoder to apply smooth melodic pitch + natural vibrato while preserving human formants."""
    x, sr = sf.read(wav_path, dtype="float64")
    if x.ndim > 1:
        x = x.mean(axis=1)
    if sr != SR:
        g = gcd(SR, sr)
        x = resample_poly(x, SR // g, sr // g)
        sr = SR

    # Trim leading/trailing silence
    amp = np.abs(x)
    idx = np.where(amp > 0.01 * np.max(amp))[0]
    if len(idx) > 0:
        x = x[max(0, idx[0] - 800) : min(len(x), idx[-1] + 1600)]

    # Gentle time-stretch to fit musical phrase (~85% of 2 bars)
    desired_samples = int(target_dur_sec * 0.85 * sr)
    if len(x) > 0 and abs(len(x) - desired_samples) > sr * 0.15:
        ratio = desired_samples / len(x)
        ratio = np.clip(ratio, 0.78, 1.25)
        new_len = int(len(x) * ratio)
        x = np.interp(np.linspace(0, len(x) - 1, new_len), np.arange(len(x)), x)

    # WORLD analysis (5ms frame period)
    f0, t = pw.harvest(x, sr, f0_floor=90.0, f0_ceil=600.0, frame_period=5.0)
    sp = pw.cheaptrick(x, f0, t, sr)
    ap = pw.d4c(x, f0, t, sr)

    # Build smooth piecewise-interpolated target melody contour with natural vibrato
    voiced = f0 > 0
    if np.any(voiced):
        n_frames = len(f0)
        note_positions = np.linspace(0, n_frames - 1, len(notes_hz))
        melody = np.interp(np.arange(n_frames), note_positions, notes_hz)

        # Add natural human vibrato (5.4 Hz, +/- 15 cents) that swells in on sustained parts
        vibrato = 1.0 + 0.0085 * np.sin(2 * np.pi * 5.4 * t)
        # Blend 82% target melody + 18% natural speech inflection for human realism
        new_f0 = np.where(voiced, (0.82 * melody + 0.18 * np.clip(f0, 150, 500)) * vibrato, 0.0)
    else:
        new_f0 = f0

    y = pw.synthesize(new_f0, sp, ap, sr, frame_period=5.0)
    peak = np.max(np.abs(y))
    if peak > 0:
        y = y / peak * 0.85
    return y.astype(np.float32)


def build_backing_track(total_bars: int = 8) -> np.ndarray:
    """Synthesize a warm 125 BPM F#m - D - A - E backing track (Rhodes pad + 808 sub + soft drums)."""
    bar_sec = 4 * BEAT_SEC
    total_samples = int(total_bars * bar_sec * SR)
    t_all = np.arange(total_samples) / SR
    mix = np.zeros(total_samples, dtype=np.float32)

    # Chords: F#m (F#3,A3,C#4,E4), Dmaj7 (D3,F#3,A3,C#4), Amaj7 (A2,E3,G#3,C#4), E6 (E3,G#3,B3,C#4)
    chords = [
        ([185.00, 220.00, 277.18, 329.63], 92.50),   # F#m7 / F#2
        ([146.83, 185.00, 220.00, 277.18], 73.42),   # Dmaj7 / D2
        ([110.00, 164.81, 207.65, 277.18], 55.00),   # Amaj7 / A1
        ([164.81, 207.65, 246.94, 277.18], 82.41),   # E6 / E2
    ]

    for bar in range(total_bars):
        freqs, bass_hz = chords[bar % 4]
        s0 = int(bar * bar_sec * SR)
        s1 = int((bar + 1) * bar_sec * SR)
        tb = np.arange(s1 - s0) / SR

        # Warm electric piano / Rhodes pad with gentle attack & release
        env = np.minimum(tb / 0.08, 1.0) * np.exp(-0.55 * tb)
        pad = np.zeros_like(tb)
        for f in freqs:
            pad += 0.16 * np.sin(2 * np.pi * f * tb) + 0.04 * np.sin(2 * np.pi * 2 * f * tb)
        mix[s0:s1] += (pad * env * 0.45).astype(np.float32)

        # Deep 808 sub-bass
        b_env = np.minimum(tb / 0.02, 1.0) * np.exp(-0.9 * tb)
        sub = 0.35 * np.sin(2 * np.pi * bass_hz * tb) + 0.08 * np.tanh(2.0 * np.sin(2 * np.pi * bass_hz * tb))
        mix[s0:s1] += (sub * b_env).astype(np.float32)

        # Soft kick on beats 0 & 2, crisp clap/snare on 1 & 3, subtle 8th hi-hats
        for beat in range(4):
            bs = s0 + int(beat * BEAT_SEC * SR)
            if beat in (0, 2):
                klen = min(int(0.22 * SR), total_samples - bs)
                kt = np.arange(klen) / SR
                kf = 48.0 + 110.0 * np.exp(-32.0 * kt)
                kick = 0.55 * np.sin(2 * np.pi * np.cumsum(kf) / SR) * np.exp(-12.0 * kt)
                mix[bs : bs + klen] += kick.astype(np.float32)
            else:
                slen = min(int(0.14 * SR), total_samples - bs)
                st = np.arange(slen) / SR
                rng = np.random.default_rng(bar * 10 + beat)
                noise = rng.normal(0, 1, slen)
                sos_bp = butter(2, [900, 6500], btype="bandpass", fs=SR, output="sos")
                snare = 0.20 * sosfilt(sos_bp, noise) * np.exp(-22.0 * st)
                mix[bs : bs + slen] += snare.astype(np.float32)

        for eighth in range(8):
            hs = s0 + int(eighth * 0.5 * BEAT_SEC * SR)
            hlen = min(int(0.05 * SR), total_samples - hs)
            ht = np.arange(hlen) / SR
            rng = np.random.default_rng(bar * 100 + eighth)
            sos_hp = butter(2, 7500, btype="highpass", fs=SR, output="sos")
            hat = 0.07 * sosfilt(sos_hp, rng.normal(0, 1, hlen)) * np.exp(-60.0 * ht)
            mix[hs : hs + hlen] += hat.astype(np.float32)

    return mix


def apply_studio_vocal_chain(vocal: np.ndarray) -> np.ndarray:
    """High-pass at 95 Hz + warm presence shelf + subtle stereo-like delay/reverb tail."""
    sos_hp = butter(4, 95, btype="highpass", fs=SR, output="sos")
    v = sosfilt(sos_hp, vocal)

    # Subtle slap/plate reverb tail (3 taps)
    wet = np.zeros_like(v)
    for delay_ms, gain in [(42, 0.14), (88, 0.09), (145, 0.05)]:
        d = int(delay_ms * SR / 1000)
        if d < len(v):
            wet[d:] += v[:-d] * gain
    sos_lp = butter(2, 4800, btype="lowpass", fs=SR, output="sos")
    wet = sosfilt(sos_lp, wet)

    out = v + wet
    peak = np.max(np.abs(out))
    return (out / peak * 0.88).astype(np.float32) if peak > 0 else out.astype(np.float32)


def main():
    bar_sec = 4 * BEAT_SEC
    total_bars = 8
    total_samples = int(total_bars * bar_sec * SR)
    vocal_track = np.zeros(total_samples, dtype=np.float32)

    print("[*] 1/4 Synthesizing natural human vocal phrases via Voicebox (kokoro:af_heart)...")
    for i, ph in enumerate(PHRASES):
        raw_wav = os.path.join(ASSETS, f"_phrase_{i}.wav")
        voicebox_tts(ph["text"], ph["voice"], raw_wav)
        sung = shape_singing_melody(raw_wav, ph["notes_hz"], target_dur_sec=2 * bar_sec)
        start = int(ph["bar_start"] * bar_sec * SR)
        end = min(start + len(sung), total_samples)
        vocal_track[start:end] += sung[: end - start]
        os.remove(raw_wav)

    vocal_stem_path = os.path.join(ASSETS, "natural_song_vocal_raw.wav")
    sf.write(vocal_stem_path, vocal_track, SR, subtype="PCM_24")

    # Optional RVC v2 pass if Jennie model is present for extra singing-voice timbre
    model_dir = os.path.join(BASE, "vocal-clone-singers/female/skills/singer-jennie/models")
    pths = glob.glob(os.path.join(model_dir, "**/*.pth"), recursive=True)
    if pths:
        print("[*] 2/4 Enhancing singing timbre via RVC v2 + RMVPE...")
        import torch, fairseq.data.dictionary
        torch.serialization.add_safe_globals([fairseq.data.dictionary.Dictionary])
        from rvc_python.infer import RVCInference

        idx = glob.glob(os.path.join(model_dir, "**/*.index"), recursive=True)
        rvc = RVCInference(device="mps" if torch.backends.mps.is_available() else "cpu")
        rvc.load_model(pths[0], version="v2", index_path=idx[0] if idx else "")
        rvc.set_params(f0up_key=0, f0method="rmvpe", index_rate=0.65, protect=0.45, resample_sr=SR)
        rvc_out = os.path.join(ASSETS, "natural_song_vocal_rvc.wav")
        rvc.infer_file(input_path=vocal_stem_path, output_path=rvc_out)
        vocal_track, _ = sf.read(rvc_out, dtype="float32")
        if len(vocal_track) < total_samples:
            vocal_track = np.pad(vocal_track, (0, total_samples - len(vocal_track)))
        else:
            vocal_track = vocal_track[:total_samples]

    print("[*] 3/4 Applying studio vocal chain & mixing with 125 BPM F#m beat...")
    vocal_processed = apply_studio_vocal_chain(vocal_track)
    backing = build_backing_track(total_bars=total_bars)

    final_mix = 0.85 * vocal_processed + 0.65 * backing
    peak = np.max(np.abs(final_mix))
    if peak > 0.92:
        final_mix = final_mix / peak * 0.92

    final_wav = os.path.join(ASSETS, "natural_realistic_song.wav")
    sf.write(final_wav, final_mix, SR, subtype="PCM_24")
    print(f"[✓] Song rendered (24-bit / 44.1 kHz): {final_wav}")

    # Reveal in Finder
    subprocess.run(["open", "-R", final_wav], check=False)


if __name__ == "__main__":
    main()
