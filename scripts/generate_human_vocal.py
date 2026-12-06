#!/usr/bin/env python3
import os, sys, subprocess
import numpy as np
import soundfile as sf
from scipy.signal import butter, sosfilt, resample_poly
from math import gcd

os.environ["PYTORCH_ENABLE_MPS_FALLBACK"] = "1"
import torch

try:
    from f5_tts.api import F5TTS
except ImportError:
    print("[!] F5-TTS missing. Install via python3 -m pip install f5-tts")
    sys.exit(1)

VOCAL_TAKES = [
    {"text": "Said your AI couldn't copy...?", "pause_ms": 350, "speed": 0.95},
    {"text": "Had to run it through the core, just to BE sure.", "pause_ms": 280, "speed": 1.05},
    {"text": "ZERO-millisecond snap! Now it's knocking at your door...", "pause_ms": 400, "speed": 1.10},
    {"text": "Special edition, yeah... but look who CRACKED the code.", "pause_ms": 300, "speed": 1.0},
    {"text": "Trained the model on your aura. Watch the frequency EXPLODE!", "pause_ms": 500, "speed": 1.05},
]


def apply_vocal_eq(audio: np.ndarray, sr: int) -> np.ndarray:
    sos = butter(4, 80, btype="highpass", fs=sr, output="sos")
    filtered = sosfilt(sos, audio)
    peak = np.max(np.abs(filtered))
    return (filtered / peak * 0.89) if peak > 0 else filtered


def launch_garageband(file_path: str):
    abs_path = os.path.abspath(file_path)
    scpt = f'''
    tell application "GarageBand" to activate
    delay 1
    tell application "Finder"
        set t to POSIX file "{abs_path}" as alias
        reveal t
        activate
    end tell
    display notification "Humanized vocal ready: Drop into your timeline." with title "Antigravity Studio"
    '''
    subprocess.run(["osascript", "-e", scpt], check=True)


def main():
    ref_audio = "vocal-clone-singers/female/skills/singer-jennie/ref/ref_jennie_hook.wav"
    ref_text = "Special edition and your AI couldn't copy"
    out_file = "assets/jennie_human_response.wav"

    if not os.path.exists(ref_audio):
        print("[*] Reference audio missing. Synthesizing clean acoustic guide...")
        os.makedirs(os.path.dirname(ref_audio), exist_ok=True)
        subprocess.run(["say", "-v", "Samantha", "-r", "150", ref_text, "-o", "assets/temp_ref.aiff"], check=True)
        subprocess.run(["ffmpeg", "-y", "-i", "assets/temp_ref.aiff", "-ar", "44100", "-ac", "1", ref_audio], check=True)
        if os.path.exists("assets/temp_ref.aiff"):
            os.remove("assets/temp_ref.aiff")

    device = "mps" if torch.backends.mps.is_available() else "cpu"
    print(f"[*] Initializing F5-TTS on Apple Silicon {device.upper()}...")
    engine = F5TTS(device=device)

    segments = []
    target_sr = 44100
    for i, take in enumerate(VOCAL_TAKES, 1):
        print(f"[*] Synthesizing take {i}/{len(VOCAL_TAKES)} (speed={take['speed']}): {take['text']}")
        wav, sr, _ = engine.infer(
            ref_file=ref_audio,
            ref_text=ref_text,
            gen_text=take["text"],
            speed=take["speed"],
        )
        wav = np.asarray(wav, dtype=np.float32)
        if sr != target_sr:
            g = gcd(target_sr, sr)
            wav = resample_poly(wav, target_sr // g, sr // g).astype(np.float32)
        segments.append(wav)
        pause_samples = int(target_sr * take["pause_ms"] / 1000)
        if pause_samples > 0:
            segments.append(np.zeros(pause_samples, dtype=np.float32))

    full_audio = np.concatenate(segments)
    processed = apply_vocal_eq(full_audio, target_sr)
    os.makedirs(os.path.dirname(out_file), exist_ok=True)
    sf.write(out_file, processed, target_sr)
    print(f"[✓] Humanized vocal rendered to: {out_file}")
    launch_garageband(out_file)


if __name__ == "__main__":
    main()
