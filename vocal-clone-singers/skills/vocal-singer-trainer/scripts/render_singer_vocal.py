#!/usr/bin/env python3
"""
render_singer_vocal.py
Wraps the local voice-clone-agent (F5-TTS) engine to synthesize a singer's
vocal stem and export a 24-bit / 44.1 kHz WAV ready for Apple GarageBand.
"""

import argparse
import os
import subprocess
import sys

VOICE_CLONE_DIR = os.path.expanduser("~/.gemini/antigravity/scratch/voice-clone-agent")


def main():
    p = argparse.ArgumentParser(description="Synthesize a cloned singer vocal stem for GarageBand")
    p.add_argument("--ref", required=True, help="Path to clean 5-15s singer reference .wav")
    p.add_argument("--ref-text", required=True, help="Exact transcript of the reference .wav")
    p.add_argument("--lyrics", default="", help="Lyrics/lines to synthesize")
    p.add_argument("--lyrics-file", default="", help="Path to lyrics text file")
    p.add_argument("--speed", type=float, default=1.0, help="Delivery speed multiplier")
    p.add_argument("--out", default="singer_vocal_24bit.wav", help="Output 24-bit 44.1kHz WAV path")
    p.add_argument("--seed", type=int, default=42)
    args = p.parse_args()

    clone_py = os.path.join(VOICE_CLONE_DIR, "clone.py")
    if not os.path.exists(clone_py):
        print(f"[-] voice-clone-agent not found at {VOICE_CLONE_DIR}", file=sys.stderr)
        sys.exit(1)

    if not os.path.exists(args.ref):
        print(f"[-] Reference audio missing: {args.ref}", file=sys.stderr)
        sys.exit(1)

    lyrics = args.lyrics
    if args.lyrics_file and os.path.exists(args.lyrics_file):
        with open(args.lyrics_file, "r", encoding="utf-8") as f:
            lyrics = f.read().strip()

    if not lyrics:
        print("[-] Provide --lyrics or --lyrics-file", file=sys.stderr)
        sys.exit(1)

    raw_tmp = args.out + ".raw.wav"
    py_bin = os.path.join(VOICE_CLONE_DIR, ".venv", "bin", "python3")
    if not os.path.exists(py_bin):
        py_bin = sys.executable

    cmd = [
        py_bin, clone_py,
        "--ref", os.path.abspath(args.ref),
        "--ref-text", args.ref_text,
        "--text", lyrics,
        "--speed", str(args.speed),
        "--seed", str(args.seed),
        "--no-master",
        "--out", os.path.abspath(raw_tmp),
    ]
    subprocess.run(cmd, check=True)

    # Convert to GarageBand-ready 24-bit / 44.1 kHz stereo PCM WAV
    ff_cmd = [
        "ffmpeg", "-y", "-i", raw_tmp,
        "-ac", "2", "-ar", "44100", "-c:a", "pcm_s24le",
        args.out,
    ]
    subprocess.run(ff_cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
    if os.path.exists(raw_tmp):
        os.remove(raw_tmp)

    print(f"[+] Singer vocal stem ready for GarageBand: {args.out}")


if __name__ == "__main__":
    main()
