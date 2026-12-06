#!/usr/bin/env python3
import os, sys, argparse, subprocess
from pathlib import Path

os.environ["PYTORCH_ENABLE_MPS_FALLBACK"] = "1"
import soundfile as sf, torch

try:
    from f5_tts.api import F5TTS
except ImportError:
    print("[!] F5-TTS missing. Run: pip install f5-tts torch torchaudio soundfile")
    sys.exit(1)


def run_pipeline(ref_path, ref_text, gen_text, out_path, no_launch=False):
    device = "mps" if torch.backends.mps.is_available() else ("cuda" if torch.cuda.is_available() else "cpu")
    print(f"[*] Engine acceleration: {device.upper()}")
    ref_file = Path(ref_path).resolve()
    out_file = Path(out_path).resolve()
    out_file.parent.mkdir(parents=True, exist_ok=True)
    if not ref_file.exists():
        raise FileNotFoundError(f"Missing: {ref_file}")

    print(f"[*] Loading F5-TTS model onto {device}...")
    engine = F5TTS(device=device)
    wav, sr, _ = engine.infer(ref_file=str(ref_file), ref_text=ref_text, gen_text=gen_text, speed=1.0)
    sf.write(str(out_file), wav, sr)
    print(f"[✓] Vocal rendered to: {out_file}")

    if not no_launch:
        print("[*] Activating GarageBand and staging asset...")
        scpt = f'''
        tell application "GarageBand" to activate
        delay 1.5
        tell application "Finder"
            set t to POSIX file "{str(out_file)}" as alias
            reveal t
            activate
        end tell
        '''
        subprocess.run(["osascript", "-e", scpt], check=True)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--ref-audio", required=True)
    p.add_argument("--ref-text", required=True)
    p.add_argument("--gen-text", required=True)
    p.add_argument("--output", default="assets/jennie_response_f5.wav")
    p.add_argument("--no-launch", action="store_true")
    args = p.parse_args()
    run_pipeline(args.ref_audio, args.ref_text, args.gen_text, args.output, args.no_launch)
