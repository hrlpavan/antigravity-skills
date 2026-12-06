---
name: vocal-clone-singers
description: >-
  Route and synthesize singing vocals across the 22-artist RVC v2 roster
  (Arijit, KK, Atif, Nusrat, Mohit, Mustafa, Irfan, Javed, Ankit, Jubin,
  Armaan, Navjot, Vishal-Shekhar, Shreya, Sunidhi, Shilpa, Lady Gaga, Dua Lipa,
  Charlie Puth, Shawn Mendes, Maroon 5, The Neighbourhood) using RMVPE/Crepe F0
  extraction and semitone transpose, or fall back to zero-shot F5-TTS via
  /vocal-singer-trainer. Use whenever the user invokes /vocal-clone-singers or
  requests any artist from the singing roster.
---

# Vocal Clone Singers — 22-Artist Roster & Inference Router

Dispatches singing voice conversion across your registered **Male & Female artist roster** via [antigravity_infer.py](../vocal-singer-trainer/scripts/antigravity_infer.py) (RVC v2 with `RMVPE` / `Crepe` $F_0$ tracking) or zero-shot `F5-TTS` via `/vocal-singer-trainer`.

For full dataset curation (`UVR5` `MDX-Net`/`Demucs v4` + `VR-DeEcho-DeReverb`, `10–25 min` dry `24-bit` mono WAV), singing pedagogy, and artist specs, read [complete-ai-singer-training-guide.md](../vocal-singer-trainer/references/complete-ai-singer-training-guide.md).

## 1. Quick Inference Command
```bash
python3 ../vocal-singer-trainer/scripts/antigravity_infer.py \
  --singer arijit \
  --input path/to/dry_guide_vocal.wav \
  --pitch 0 \
  --index_rate 0.75
```
- Omit `--pitch` to use the artist's default transpose (`0` for male-to-male, `+12` for male-guide-to-female-artist).

## 2. Registered Artist Roster

### Male Artists
| Key | Artist | Vocal Style & Register | F0 Method | Default Shift |
| :--- | :--- | :--- | :--- | :--- |
| `arijit` | Arijit Singh | Emotional Tenor / Balanced Chest-Mix | `rmvpe` | `0` |
| `kk` | KK (Krishnakumar Kunnath) | High Tenor / Powerful Chest Belt | `rmvpe` | `0` |
| `atif` | Atif Aslam | Tenor / Raspy Edge & Vocal Fry | `crepe` | `0` |
| `nusrat` | Nusrat Fateh Ali Khan | Heavy Baritone-Tenor / Sufi Qawwali Runs | `crepe` | `0` |
| `mohit` | Mohit Chauhan | Baritone-Tenor / Breathy Acoustic Folk | `rmvpe` | `0` |
| `mustafa` | Mustafa Zahid | Rock Tenor / Gritty Distortion | `crepe` | `0` |
| `irfan` | Mohammad Irfan | Soft Melodic Tenor | `rmvpe` | `0` |
| `javed` | Javed Ali | High Lyric Tenor / Sufi Semi-Classical | `rmvpe` | `0` |
| `ankit` | Ankit Tiwari | High Tenor / Melodramatic Mix | `rmvpe` | `0` |
| `jubin` | Jubin Nautiyal | Soft Lyric Tenor | `rmvpe` | `0` |
| `armaan` | Armaan Malik | Modern Pop Tenor / Agile Ornamentations | `rmvpe` | `0` |
| `navjot` | Navjot Ahuja | Indie Melodic / Textured Mid-Range | `rmvpe` | `0` |
| `vishal-shekhar` | Vishal–Shekhar | Heavy Power Baritone / Pop Tenor | `crepe` | `0` |
| `charlie` | Charlie Puth | Light Tenor / Head-Voice Falsetto | `rmvpe` | `0` |
| `shawn` | Shawn Mendes | Contemporary Pop Tenor | `rmvpe` | `0` |
| `maroon5` | Maroon 5 (Adam Levine) | High Tenor / Nasal Mix & Falsetto | `rmvpe` | `0` |
| `theneighbourhood` | The Neighbourhood | Alternative Indie / Laid-back Monotone | `rmvpe` | `0` |

### Female Artists
| Key | Artist | Vocal Style & Register | F0 Method | Default Shift |
| :--- | :--- | :--- | :--- | :--- |
| `shreya` | Shreya Ghoshal | Lyric Soprano / Bell Tone Resonance | `rmvpe` | `+12` |
| `sunidhi` | Sunidhi Chauhan | Power Mezzo-Soprano / Rich Belt | `rmvpe` | `+12` |
| `shilpa` | Shilpa Rao | Warm Contralto / Resonant Low Register | `rmvpe` | `+12` |
| `ladygaga` | Lady Gaga | Theatrical Mezzo-Soprano / Wide Vibrato | `crepe` | `+12` |
| `dualipa` | Dua Lipa | Deep Contralto / Vocal Fry & Dark Formant | `rmvpe` | `+12` |
