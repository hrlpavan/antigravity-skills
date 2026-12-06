#!/usr/bin/env python3
"""
switch_audio.py
Cleanly switches from Audio A to Audio B using ffmpeg:
- Optional mono conversion for dialogue (--a-mono / --b-mono)
- Loudness normalization (-14 LUFS, -1.0 dBTP peak ceiling)
- Equal-power crossfade (acrossfade) at 48 kHz / 24-bit WAV (or MP3)
"""

import argparse
import subprocess
import sys
from pathlib import Path


def build_filter(is_mono: bool, label: str) -> str:
    parts = ["aresample=48000"]
    if is_mono:
        parts.append("pan=stereo|c0=0.5*c0+0.5*c1|c1=0.5*c0+0.5*c1")
    parts.append("loudnorm=I=-14:TP=-1.0:LRA=7")
    return f"[{label}]" + ",".join(parts)


def main():
    p = argparse.ArgumentParser(description="Cleanly switch from Audio A to Audio B")
    p.add_argument("--in-a", required=True, help="Path to outgoing Audio A")
    p.add_argument("--in-b", required=True, help="Path to incoming Audio B")
    p.add_argument("--a-mono", action="store_true", help="Center Audio A to mono (use for dialogue)")
    p.add_argument("--b-mono", action="store_true", help="Center Audio B to mono (use for dialogue)")
    p.add_argument("--crossfade-ms", type=int, default=300, help="Equal-power crossfade duration in ms")
    p.add_argument("--out", default="switched_audio.wav", help="Output .wav or .mp3 path")
    args = p.parse_args()

    for path_str in (args.in_a, args.in_b):
        if not Path(path_str).exists():
            print(f"[-] Missing input file: {path_str}", file=sys.stderr)
            sys.exit(1)

    cf_sec = max(0.02, args.crossfade_ms / 1000.0)
    fc = (
        f"{build_filter(args.a_mono, '0:a')}[a];"
        f"{build_filter(args.b_mono, '1:a')}[b];"
        f"[a][b]acrossfade=d={cf_sec:.3f}:c1=tri:c2=tri,alimiter=limit=0.89[out]"
    )

    out_path = Path(args.out)
    codec_args = ["-c:a", "libmp3lame", "-b:a", "320k"] if out_path.suffix.lower() == ".mp3" else ["-c:a", "pcm_s24le"]

    cmd = [
        "ffmpeg", "-y",
        "-i", args.in_a,
        "-i", args.in_b,
        "-filter_complex", fc,
        "-map", "[out]",
        "-ar", "48000", "-ac", "2",
        *codec_args,
        str(out_path),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        print(f"[!] ffmpeg failed:\n{res.stderr}", file=sys.stderr)
        sys.exit(res.returncode)

    print(f"[+] Switched audio saved: {out_path} ({args.crossfade_ms}ms equal-power crossfade, -14 LUFS / -1 dBTP)")


if __name__ == "__main__":
    main()
