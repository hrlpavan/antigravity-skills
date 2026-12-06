#!/usr/bin/env python3
"""
anyma_remix_engine.py
Isolates vocal stems (via demucs) and renders an Anyma-style tempo/echo-aligned
vocal stem ready for melodic techno instrumental assembly.
"""

import argparse
import shutil
import subprocess
import sys
from pathlib import Path


def run_cmd(cmd: list[str]):
    print(f"[*] Executing: {' '.join(cmd)}")
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        print(f"[!] Error: {res.stderr}", file=sys.stderr)
        sys.exit(1)
    return res.stdout


def generate_anyma_remix(input_audio: str, target_bpm: int = 126, target_key: str = "Fmin"):
    input_path = Path(input_audio)
    if not input_path.exists():
        print(f"[-] Input file not found: {input_audio}", file=sys.stderr)
        sys.exit(1)

    output_dir = Path("outputs/anyma_remixes")
    output_dir.mkdir(parents=True, exist_ok=True)
    stems_dir = output_dir / f"stems_{input_path.stem}"
    stems_dir.mkdir(parents=True, exist_ok=True)

    if shutil.which("demucs"):
        print("\n[1/3] Isolating vocals with Demucs...")
        run_cmd(["demucs", "--two-stems=vocals", "-o", str(stems_dir), str(input_path)])
        vocal_stem = stems_dir / "htdemucs" / input_path.stem / "vocals.wav"
    else:
        print("\n[1/3] Demucs not installed; using input audio directly as vocal stem...")
        vocal_stem = input_path

    print(f"\n[2/3] Applying Anyma Vocal DSP Chain ({target_bpm} BPM, {target_key})...")
    output_master = output_dir / f"{input_path.stem}_Anyma_Remix_Stem.wav"

    run_cmd([
        "ffmpeg", "-y", "-i", str(vocal_stem),
        "-af", f"asetrate=44100*({target_bpm}/120),aresample=44100,highpass=f=100,aecho=0.8:0.7:250:0.3",
        "-c:a", "pcm_s24le", "-ar", "44100", "-ac", "2",
        str(output_master),
    ])

    print(f"\n[3/3] Done! 24-bit Anyma-aligned vocal stem saved at:\n    {output_master}")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Anyma Melodic Techno Remix Engine")
    p.add_argument("--input", required=True, help="Input vocal or song file")
    p.add_argument("--bpm", type=int, default=126, help="Target BPM (124-128)")
    p.add_argument("--key", type=str, default="Fmin", help="Target Musical Key")
    args = p.parse_args()
    generate_anyma_remix(args.input, args.bpm, args.key)
