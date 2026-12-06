#!/usr/bin/env python3
"""
antigravity_infer.py
22-artist RVC v2 singing voice conversion dispatcher for vocal-clone-singers.
"""

import argparse
import subprocess
import sys
from pathlib import Path

SINGER_REGISTRY = {
    "arijit": {"weights": "weights/arijit.pth", "index": "logs/arijit.index", "f0": "rmvpe", "shift": 0},
    "kk": {"weights": "weights/kk.pth", "index": "logs/kk.index", "f0": "rmvpe", "shift": 0},
    "atif": {"weights": "weights/atif.pth", "index": "logs/atif.index", "f0": "crepe", "shift": 0},
    "nusrat": {"weights": "weights/nusrat.pth", "index": "logs/nusrat.index", "f0": "crepe", "shift": 0},
    "mohit": {"weights": "weights/mohit.pth", "index": "logs/mohit.index", "f0": "rmvpe", "shift": 0},
    "mustafa": {"weights": "weights/mustafa.pth", "index": "logs/mustafa.index", "f0": "crepe", "shift": 0},
    "irfan": {"weights": "weights/irfan.pth", "index": "logs/irfan.index", "f0": "rmvpe", "shift": 0},
    "javed": {"weights": "weights/javed.pth", "index": "logs/javed.index", "f0": "rmvpe", "shift": 0},
    "ankit": {"weights": "weights/ankit.pth", "index": "logs/ankit.index", "f0": "rmvpe", "shift": 0},
    "jubin": {"weights": "weights/jubin.pth", "index": "logs/jubin.index", "f0": "rmvpe", "shift": 0},
    "armaan": {"weights": "weights/armaan.pth", "index": "logs/armaan.index", "f0": "rmvpe", "shift": 0},
    "navjot": {"weights": "weights/navjot.pth", "index": "logs/navjot.index", "f0": "rmvpe", "shift": 0},
    "vishal-shekhar": {"weights": "weights/vishal_shekhar.pth", "index": "logs/vishal_shekhar.index", "f0": "crepe", "shift": 0},
    "shreya": {"weights": "weights/shreya.pth", "index": "logs/shreya.index", "f0": "rmvpe", "shift": 12},
    "sunidhi": {"weights": "weights/sunidhi.pth", "index": "logs/sunidhi.index", "f0": "rmvpe", "shift": 12},
    "shilpa": {"weights": "weights/shilpa.pth", "index": "logs/shilpa.index", "f0": "rmvpe", "shift": 12},
    "ladygaga": {"weights": "weights/gaga.pth", "index": "logs/gaga.index", "f0": "crepe", "shift": 12},
    "dualipa": {"weights": "weights/dualipa.pth", "index": "logs/dualipa.index", "f0": "rmvpe", "shift": 12},
    "charlie": {"weights": "weights/charlie.pth", "index": "logs/charlie.index", "f0": "rmvpe", "shift": 0},
    "shawn": {"weights": "weights/shawn.pth", "index": "logs/shawn.index", "f0": "rmvpe", "shift": 0},
    "maroon5": {"weights": "weights/maroon5.pth", "index": "logs/maroon5.index", "f0": "rmvpe", "shift": 0},
    "theneighbourhood": {"weights": "weights/thenbhd.pth", "index": "logs/thenbhd.index", "f0": "rmvpe", "shift": 0},
}


def render_vocal(singer_key: str, input_path: str, pitch_override: int | None = None, index_rate: float = 0.75):
    singer_key = singer_key.lower().replace("/singer-", "").strip()

    if singer_key not in SINGER_REGISTRY:
        print(f"[!] Error: Model key '{singer_key}' is not registered.", file=sys.stderr)
        print(f"Available keys: {', '.join(SINGER_REGISTRY.keys())}", file=sys.stderr)
        sys.exit(1)

    profile = SINGER_REGISTRY[singer_key]
    pitch = pitch_override if pitch_override is not None else profile["shift"]

    input_file = Path(input_path)
    if not input_file.exists():
        print(f"[!] Error: Target audio file not found at '{input_path}'", file=sys.stderr)
        sys.exit(1)

    output_dir = Path("outputs")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_file = output_dir / f"{singer_key}_{input_file.stem}_output.wav"

    cmd = [
        sys.executable, "-m", "rvc.infer",
        "--model_path", profile["weights"],
        "--index_path", profile["index"],
        "--input_path", str(input_file),
        "--output_path", str(output_file),
        "--f0_method", profile["f0"],
        "--pitch", str(pitch),
        "--index_rate", str(index_rate),
    ]
    print(f"[*] Running: {' '.join(cmd)}")
    res = subprocess.run(cmd)
    if res.returncode == 0:
        print(f"[+] Synthesis Complete: {output_file}")
    else:
        print(f"[!] Synthesis Failed with exit code {res.returncode}", file=sys.stderr)
        sys.exit(res.returncode)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Antigravity Singer Voice Conversion Engine (RVC v2)")
    p.add_argument("--singer", required=True, help="Registered singer alias (e.g. arijit, kk, shreya)")
    p.add_argument("--input", required=True, help="Path to input dry vocal stem (.wav)")
    p.add_argument("--pitch", type=int, default=None, help="Transpose offset in semitones (-12 to +12)")
    p.add_argument("--index_rate", type=float, default=0.75, help="Feature index blending rate")
    args = p.parse_args()
    render_vocal(args.singer, args.input, args.pitch, args.index_rate)
