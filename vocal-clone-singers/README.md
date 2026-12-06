# Vocal Clone Singers

Sub-niche of `antigravity-skills` powered by your local **`voice-clone-agent`** engine (`/Users/pavankumars/.gemini/antigravity/scratch/voice-clone-agent/` — F5-TTS Flow-Matching Diffusion + Kokoro-82M + FFmpeg mastering).

Organized by **gender** (`female/` and `male/`), where each trained singer has their own `/singer-<name>` skill so you can name any singer when creating a song and synthesize a GarageBand-ready `24-bit / 44.1 kHz` vocal stem.

## Structure

- **`/vocal-singer-trainer`** ([SKILL.md](./skills/vocal-singer-trainer/SKILL.md)) — Register and train a new male or female singer from a 5–15s clean vocal reference `.wav` + transcript, creating a new `/singer-<name>` skill.
- **`female/`** ([README.md](./female/README.md)) — Female singer skills (e.g. `/singer-lisa`).
- **`male/`** ([README.md](./male/README.md)) — Male singer skills (e.g. `/singer-mitraz`).

## References

- [Singing Voice Fundamentals & AI Model Training Guide](./skills/vocal-singer-trainer/references/ai-singing-model-training-guide.md) — Breath support, vocal registers (*chest/mix/head*), formants, `4.5–6.5 Hz` vibrato, dry dataset curation, RVC (`Crepe`/`RMVPE`), and DiffSinger SVS.
