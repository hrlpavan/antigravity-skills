# Vocal Clone Singers

Sub-niche of `antigravity-skills` powered by your local **`voice-clone-agent`** engine (`/Users/pavankumars/.gemini/antigravity/scratch/voice-clone-agent/` — F5-TTS Flow-Matching Diffusion + Kokoro-82M + FFmpeg mastering).

Organized by **gender** (`female/` and `male/`), where each trained singer has their own `/singer-<name>` skill so you can name any singer when creating a song and synthesize a GarageBand-ready `24-bit / 44.1 kHz` vocal stem.

## Structure

- **`/vocal-clone-singers`** ([SKILL.md](./skills/vocal-clone-singers/SKILL.md)) — 22-artist RVC v2 singing roster & inference router (`RMVPE` / `Crepe` $F_0$ tracking + semitone transpose).
- **`/vocal-singer-trainer`** ([SKILL.md](./skills/vocal-singer-trainer/SKILL.md)) — Register and train a new male or female singer from a 5–15s clean vocal reference `.wav` + transcript, or `10–25 min` dry RVC dataset.
- **`female/`** ([README.md](./female/README.md)) — Female singer skills (`/singer-lisa`, `/singer-ariana`, plus `shreya`, `sunidhi`, `shilpa`, `ladygaga`, `dualipa` in `/vocal-clone-singers`).
- **`male/`** ([README.md](./male/README.md)) — Male singer skills (`/singer-mitraz`, plus `arijit`, `kk`, `atif`, `nusrat`, `mohit`, `mustafa`, `irfan`, `javed`, `ankit`, `jubin`, `armaan`, `navjot`, `vishal-shekhar`, `charlie`, `shawn`, `maroon5`, `theneighbourhood` in `/vocal-clone-singers`).

## References

- [Complete AI Singer Training & Slash Command Guide](./skills/vocal-singer-trainer/references/complete-ai-singer-training-guide.md) — Full 22-artist registry, UVR5 `MDX-Net`/`Demucs v4` + `VR-DeEcho-DeReverb` dataset pipeline, and `antigravity_infer.py` RVC v2 runner.
- [Singing Voice Fundamentals & AI Model Training Guide](./skills/vocal-singer-trainer/references/ai-singing-model-training-guide.md) — Breath support, vocal registers (*chest/mix/head*), formants, `4.5–6.5 Hz` vibrato, dry dataset curation, RVC (`Crepe`/`RMVPE`), and DiffSinger SVS.
