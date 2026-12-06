# Complete AI Singer Training & Antigravity Slash Command Guide

This comprehensive manual provides an end-to-end framework for curating datasets, training voice models, and deploying an autonomous **Antigravity `/` slash command skill** capable of rendering vocals across all artists from your roster.

---

## 1. Fundamentals of Singing Voice Mechanics

Understanding human vocal pedagogy is essential for evaluating dataset consistency, pitch tracking ($F_0$), and formants ($F_1, F_2, F_3$).

### A. Breath Support & Diaphragmatic Mechanics
* **Acoustic Function**: Continuous subglottic air pressure ensures stable dynamic energy and pitch envelopes.
* **Impact on Voice AI**: Uneven breath control causes $F_0$ jitter, microtonal drift, and amplitude dips.
* **Curated Guide**:
  * [Stop Singing from Your Throat & Proper Vocal Technique (VoxGuru)](http://www.youtube.com/watch?v=j8GELlbYlBk)

### B. Vocal Registers & Break Management
* **Modal / Chest Voice**: Dominant in the lower-to-mid octaves; thicker vocal fold contact and rich fundamental harmonics ($H_1, H_2$).
* **Head Voice / Falsetto**: Elongated, thinner fold contact; produces higher frequency resonance without chest weight.
* **Mixed Voice (*Passaggio*)**: The critical transition area. Voice models must train on seamless mixed-register passages to avoid breaking when shifting across octaves.
* **Curated Guides**:
  * [Introduction to Vocal Registers: Head Voice & Chest Voice (VoxGuru)](http://www.youtube.com/watch?v=9XNZECkuN2U)
  * [Chest Voice, Mix Voice, and Head Voice Explained (Tyler Wysong)](http://www.youtube.com/watch?v=dQ35m6p759Y)

### C. Pitch, Modulation, and Vibrato
* **Vibrato Mechanism**: Controlled oscillation between $4.5\text{ and }6.5\text{ Hz}$ accompanied by amplitude modulation.
* **Impact on Voice AI**: When using pitch algorithms like `RMVPE` or `Crepe`, clean vibrato keeps the pitch curve smooth rather than stair-stepped.
* **Curated Guides**:
  * [How to Sing with Natural Vibrato (AmaZane Channel)](http://www.youtube.com/watch?v=d5uWwYOMr4Q)
  * [How to Sing a Vibrato (VoxGuru)](http://www.youtube.com/watch?v=Cr3GpnrVPbs)
  * [Vibrato Exercise - Improve Vocal Vibrato (Power To Sing)](http://www.youtube.com/watch?v=OLfwxzY-l7o)
  * [Daily Singing Warmup for Beginners (VoxGuru)](http://www.youtube.com/watch?v=b66-sa8kvE4)

---

## 2. Dataset Curation & Model Training Pipeline

### A. Audio Quality Standards
* **Sample Rate**: $44.1\text{ kHz}$ or $48\text{ kHz}$ (match the vocoder configuration).
* **Bit Depth**: 24-bit or 32-bit float mono WAV.
* **Duration**: 10 to 25 minutes of dry, clean acapella slices per artist.
* **Stem Isolation**: Separate acapellas using **Ultimate Vocal Remover (UVR5)** with `MDX-Net` or `Demucs v4`. Apply the `VR-DeEcho-DeReverb` model to remove ambient room reflections.

### B. Engineering & SVS Architecture Guides
* [How to Make the PERFECT Dataset for AI Voice Training (Jarods Journey)](http://www.youtube.com/watch?v=9lsSSPnF67Q)
* [How to Train an RVC AI Voice Model in Applio (AiThatSpeaks)](http://www.youtube.com/watch?v=aK74dT5VCHs)
* [Complete RVC v2 AI Voice Model Training Guide](http://www.youtube.com/watch?v=xACQMNA-iB4)
* [Singing Voice Synthesis: Data Curation, Modeling, and Evaluation (Jiatong Shi)](http://www.youtube.com/watch?v=AiFTBrkfO18)

---

## 3. Artist Vocal Registry & Slash Command Routing

Below is the complete profile matrix for each artist requested, including vocal characteristics and default Antigravity routing parameters:

| Slash Command | Artist | Vocal Style & Register | Recommended Pitch Extractor | Default Transpose (Semitones) | Model Artifact Path |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `/singer-arijit` | Arijit Singh | Emotional Tenor / Balanced Chest-Mix | RMVPE | `0` | `weights/arijit.pth` |
| `/singer-kk` | KK (Krishnakumar Kunnath) | High Tenor / Powerful Chest Belt | RMVPE | `0` | `weights/kk.pth` |
| `/singer-atif` | Atif Aslam | Tenor / Raspy Edge & Vocal Fry | Crepe | `0` | `weights/atif.pth` |
| `/singer-nusrat` | Nusrat Fateh Ali Khan | Heavy Baritone-Tenor / Sufi Qawwali Runs | Crepe | `0` | `weights/nusrat.pth` |
| `/singer-mohit` | Mohit Chauhan | Baritone-Tenor / Breathy Acoustic Folk | RMVPE | `0` | `weights/mohit.pth` |
| `/singer-mustafa` | Mustafa Zahid | Rock Tenor / Gritty Distortion | Crepe | `0` | `weights/mustafa.pth` |
| `/singer-irfan` | Mohammad Irfan | Soft Melodic Tenor | RMVPE | `0` | `weights/irfan.pth` |
| `/singer-javed` | Javed Ali | High Lyric Tenor / Sufi Semi-Classical | RMVPE | `0` | `weights/javed.pth` |
| `/singer-ankit` | Ankit Tiwari | High Tenor / Melodramatic Mix | RMVPE | `0` | `weights/ankit.pth` |
| `/singer-jubin` | Jubin Nautiyal | Soft Lyric Tenor | RMVPE | `0` | `weights/jubin.pth` |
| `/singer-armaan` | Armaan Malik | Modern Pop Tenor / Agile Ornamentations | RMVPE | `0` | `weights/armaan.pth` |
| `/singer-navjot` | Navjot Ahuja | Indie Melodic / Textured Mid-Range | RMVPE | `0` | `weights/navjot.pth` |
| `/singer-vishal-shekhar` | Vishal–Shekhar | Heavy Power Baritone / Pop Tenor | Crepe | `0` | `weights/vishal_shekhar.pth` |
| `/singer-shreya` | Shreya Ghoshal | Lyric Soprano / Bell Tone Resonance | RMVPE | `+12` (if male input) | `weights/shreya.pth` |
| `/singer-sunidhi` | Sunidhi Chauhan | Power Mezzo-Soprano / Rich Belt | RMVPE | `+12` (if male input) | `weights/sunidhi.pth` |
| `/singer-shilpa` | Shilpa Rao | Warm Contralto / Resonant Low Register | RMVPE | `+12` (if male input) | `weights/shilpa.pth` |
| `/singer-ladygaga` | Lady Gaga | Theatrical Mezzo-Soprano / Wide Vibrato | Crepe | `+12` (if male input) | `weights/gaga.pth` |
| `/singer-dualipa` | Dua Lipa | Deep Contralto / Vocal Fry & Dark Formant | RMVPE | `+12` (if male input) | `weights/dualipa.pth` |
| `/singer-charlie` | Charlie Puth | Light Tenor / Head-Voice Falsetto Transitions| RMVPE | `0` | `weights/charlie.pth` |
| `/singer-shawn` | Shawn Mendes | Contemporary Pop Tenor | RMVPE | `0` | `weights/shawn.pth` |
| `/singer-maroon5` | Maroon 5 (Adam Levine)| High Tenor / Nasal Mix & Falsetto | RMVPE | `0` | `weights/maroon5.pth` |
| `/singer-theneighbourhood`| The Neighbourhood | Alternative Indie / Laid-back Monotone | RMVPE | `0` | `weights/thenbhd.pth` |

---

## 4. Antigravity Skill Specification (`SKILL.md`)

Place this file under `.agent/skills/vocal-clone-singers.md` within your Antigravity environment to declare the skill, trigger regex, and parameter bindings.

```markdown
---
name: vocal-clone-singers
description: Autonomous singing voice inference pipeline for target vocal clones in Antigravity.
version: 2.1.0
triggers:
  - "/singer-"
parameters:
  - name: input_audio
    type: string
    description: Path to dry vocal stem or input recording
    required: true
  - name: pitch
    type: integer
    description: Semitone transpose offset (-12 to +12)
    required: false
---

# Antigravity Skill: Vocal Clone Singers

### Supported Slash Commands:
- `/singer-arijit <audio_path> [pitch]`
- `/singer-kk <audio_path> [pitch]`
- `/singer-atif <audio_path> [pitch]`
- `/singer-nusrat <audio_path> [pitch]`
- `/singer-mohit <audio_path> [pitch]`
- `/singer-mustafa <audio_path> [pitch]`
- `/singer-irfan <audio_path> [pitch]`
- `/singer-javed <audio_path> [pitch]`
- `/singer-ankit <audio_path> [pitch]`
- `/singer-jubin <audio_path> [pitch]`
- `/singer-armaan <audio_path> [pitch]`
- `/singer-navjot <audio_path> [pitch]`
- `/singer-vishal-shekhar <audio_path> [pitch]`
- `/singer-shreya <audio_path> [pitch]`
- `/singer-sunidhi <audio_path> [pitch]`
- `/singer-shilpa <audio_path> [pitch]`
- `/singer-ladygaga <audio_path> [pitch]`
- `/singer-dualipa <audio_path> [pitch]`
- `/singer-charlie <audio_path> [pitch]`
- `/singer-shawn <audio_path> [pitch]`
- `/singer-maroon5 <audio_path> [pitch]`
- `/singer-theneighbourhood <audio_path> [pitch]`
```

---

## 5. Antigravity Inference Execution Script (`scripts/antigravity_infer.py`)

This Python runner handles model dispatching, parameter substitution, and synthesis output generation when triggered by an Antigravity command.

```python
#!/usr/bin/env python3
import argparse
import os
import sys
from pathlib import Path

# Registry linking each slash key to weights, index, F0 tracker, and default pitch transpose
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

def render_vocal(singer_key: str, input_path: str, pitch_override: int = None, index_rate: float = 0.75):
    singer_key = singer_key.lower().replace("/singer-", "").strip()

    if singer_key not in SINGER_REGISTRY:
        print(f"[!] Error: Model key '{singer_key}' is not registered.")
        print(f"Available keys: {', '.join(SINGER_REGISTRY.keys())}")
        sys.exit(1)

    profile = SINGER_REGISTRY[singer_key]
    pitch = pitch_override if pitch_override is not None else profile["shift"]

    input_file = Path(input_path)
    if not input_file.exists():
        print(f"[!] Error: Target audio file not found at '{input_path}'")
        sys.exit(1)

    output_dir = Path("outputs")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_file = output_dir / f"{singer_key}_{input_file.stem}_output.wav"

    cmd = (
        f"python -m rvc.infer "
        f"--model_path {profile['weights']} "
        f"--index_path {profile['index']} "
        f"--input_path {input_file} "
        f"--output_path {output_file} "
        f"--f0_method {profile['f0']} "
        f"--pitch {pitch} "
        f"--index_rate {index_rate}"
    )

    print(f"[*] Running Antigravity command execution: {cmd}")
    exit_code = os.system(cmd)

    if exit_code == 0:
        print(f"[✓] Synthesis Complete: {output_file}")
    else:
        print(f"[!] Synthesis Failed with exit code {exit_code}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Antigravity Singer Voice Conversion Engine")
    parser.add_argument("--singer", required=True, help="Registered singer alias (e.g. arijit, kk, shreya)")
    parser.add_argument("--input", required=True, help="Path to input audio vocal stem")
    parser.add_argument("--pitch", type=int, default=None, help="Transpose offset in semitones")
    parser.add_argument("--index_rate", type=float, default=0.75, help="Feature index blending rate")
    args = parser.parse_args()

    render_vocal(args.singer, args.input, args.pitch, args.index_rate)
```

---

## 6. Antigravity Agent Configuration (`.agent/config.json`)

To enable the agent to interpret slash commands autonomously in your workspace, configure the skill dispatcher in your agent config file:

```json
{
  "skills": [
    {
      "name": "vocal-clone-singers",
      "path": ".agent/skills/vocal-clone-singers.md",
      "command_prefix": "/singer-",
      "action_handler": "python scripts/antigravity_infer.py --singer {command_suffix} --input {argument_0} --pitch {argument_1}"
    }
  ]
}
```

---

## 7. Quick Start Usage Examples

Once configured, invoke any target singer directly inside your Antigravity conversation or terminal:

1. **Synthesize with Arijit Singh** (Original pitch):
   ```bash
   /singer-arijit assets/audio/raw_vocals.wav
   ```
2. **Synthesize with Shreya Ghoshal** (Transpose +12 semitones from male guide track):
   ```bash
   /singer-shreya assets/audio/raw_vocals.wav 12
   ```
3. **Synthesize with Atif Aslam** (Using Crepe pitch detection for expressive raspy breaks):
   ```bash
   /singer-atif assets/audio/unplugged_take.wav 0
   ```