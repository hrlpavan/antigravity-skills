# Viral Velocity Editor (Antigravity Skill)

Turn any raw video clip or scenepack into a beat-synced velocity edit (`60fps` MP4) and an editable DaVinci Resolve FCP7 `.xml` timeline.

## Features
- **Viral Dialogue Discovery:** Word-level transcription with `faster-whisper` (`word_timestamps=True`).
- **Continuous One-Flow Dialogue:** Zero jump cuts on the speaker's face, plus generous pre/post audio handles (`dlg_continuous.wav`) for trimming/extending in DaVinci Resolve.
- **Tahacreate-Style Editorial Captions:** `Open Sans` with tight negative tracking (`-1.2`), max 1–3 words, white/muted-silver hierarchy, zero glow, and Golden Ratio edge-anchored placement (never overlaps faces).
- **Smooth Velocity Montage:** Ease-in/out speed ramping (`setpts` + `minterpolate` 60fps blend) synced to `librosa` beat drops.
- **Editable DaVinci Resolve XML:** Linked directly to your original 4K raw file, unlocked audio levels, native `V2` Text titles, and `REPLACE_ME_Last_Clip` placeholder.

## Installation as an Antigravity Skill
```bash
ln -s "$(pwd)" ~/.gemini/config/skills/viral-velocity-editor
```
