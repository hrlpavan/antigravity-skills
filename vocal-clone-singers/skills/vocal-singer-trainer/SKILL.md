---
name: vocal-singer-trainer
description: >-
  Train and register new male or female human singer voice skills using the
  local voice-clone-agent engine (F5-TTS Flow-Matching Diffusion + Kokoro-82M)
  so any named singer (e.g. Lisa, Mitraz) can be invoked via /singer-<name> to
  synthesize 24-bit / 44.1 kHz vocal stems for Apple GarageBand. Use whenever
  the user invokes /vocal-singer-trainer or asks to train/add a singer voice.
---

# Vocal Singer Trainer

Registers and trains named **Male** and **Female** singer skills backed by your local **`voice-clone-agent`** engine (`/Users/pavankumars/.gemini/antigravity/scratch/voice-clone-agent/`).

## 1. Local Engine Prerequisite
Ensure `voice-clone-agent` is installed (`./setup_mac.sh` inside `/Users/pavankumars/.gemini/antigravity/scratch/voice-clone-agent/` if `.venv` is not yet created).

## 2. How to Train an AI Model to Sing
For full vocal pedagogy, register mechanics, vibrato physics, and RVC/DiffSinger training workflows, read [references/ai-singing-model-training-guide.md](./references/ai-singing-model-training-guide.md) and the 22-artist RVC v2 manual [references/complete-ai-singer-training-guide.md](./references/complete-ai-singer-training-guide.md).

### Singing Mechanics Checklist (Evaluate Every Singer Dataset)
- **Breath Support ($P_{sub}$)**: Steady diaphragmatic support prevents pitch sagging and $F_0$/RMS drops.
- **Registers & Passaggio**: Include **Chest**, **Mixed**, and **Head** voice phrases so the model doesn't crack across octave jumps.
- **Formants & Vibrato**: Preserve natural vowel formants ($F_1, F_2, F_3$) and organic **`4.5–6.5 Hz` vibrato** on sustained notes (avoid flat, robotic pitch steps).
- **Dry Singing Dataset Rules**:
  - `44.1 kHz` or `48 kHz`, `24-bit` / `32-bit float` WAV, **zero reverb, chorus, compression, auto-tune, or instrument bleed**.
  - Slice into **`3–10 second`** single-breath melodic phrases for RVC/F5-TTS, or full phoneme + MIDI/MusicXML aligned clips for DiffSinger SVS.

### Singing Synthesis Paths
1. **Zero-Shot Flow Matching (`voice-clone-agent` F5-TTS)**: Fast tone & phrasing cloning from a clean `5–15s` dry vocal reference.
2. **Pitch-Tracked Singing Conversion (RVC v2 / Applio)**: Use **`RMVPE`** or **`Crepe`** $F_0$ extraction to follow exact sung melodies and vibrato without losing timbre.
3. **Score-to-Singing (DiffSinger / SVS)**: Pair phoneme-aligned audio with MIDI/MusicXML notes for full score-driven singing synthesis.

## 3. Register a New Male or Female Singer Skill
1. **Pick Gender & Name**: `female` or `male`, e.g. `lisa` → `vocal-clone-singers/female/skills/singer-lisa/`.
2. **Prepare Clean Reference Audio (`5–15s` dry acapella/vocal)**:
   - Trim and normalize to mono `24 kHz / 44.1 kHz` WAV without background music:
     ```bash
     ffmpeg -y -i raw_vocal.wav -ss 00:00:05 -t 12 -af "highpass=f=80" -ar 24000 -ac 1 references/ref.wav
     ```
   - Save the exact spoken/sung words of that clip in `references/ref_text.txt`.
3. **Create `SKILL.md`**:
   - Set `name: singer-<name>` and document their **Vocal DNA** (gender, range, registers, vibrato, breathiness, EQ/compression chain for GarageBand) + command to run [scripts/render_singer_vocal.py](./scripts/render_singer_vocal.py).
4. **Update Indexes & Link**:
   - Add the singer to `vocal-clone-singers/<gender>/README.md`.
   - Run `./install.sh` from the repo root so `/singer-<name>` is available globally.

## 4. Synthesize a Singer Vocal Stem for GarageBand
```bash
python3 scripts/render_singer_vocal.py \
  --ref <singer_dir>/references/ref.wav \
  --ref-text "$(cat <singer_dir>/references/ref_text.txt)" \
  --lyrics-file lyrics.txt \
  --speed 1.0 \
  --out singer_lead_24bit.wav
```
Import `singer_lead_24bit.wav` onto a vocal track in Apple GarageBand and pair with `/garageband-audio-engineering`.
