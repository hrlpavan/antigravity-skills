---
name: viral-velocity-editor
description: Turn any raw video clip or scenepack into a beat-synced velocity edit with viral dialogue discovery, Tahacreate-style Open Sans Golden Ratio captions, YouTube hacker/moody music, dynamic sidechain audio ducking, and an editable DaVinci Resolve FCP7 XML timeline. Use when the user provides a raw clip and asks for a velocity edit, Shorts/Reels/widescreen edit, or DaVinci Resolve timeline.
---

# Viral Velocity Editor

End-to-end workflow to turn a raw video file into both a finished `60fps` MP4 edit and a fully editable DaVinci Resolve FCP7 `.xml` timeline linked directly to the original source footage.

## Prerequisites
- `ffmpeg` & `ffprobe`
- `yt-dlp` (`brew install yt-dlp`)
- Python 3.11+ with `faster-whisper`, `librosa`, `soundfile`, `numpy`
- `OpenSans.ttf` installed in `~/Library/Fonts/` (auto-downloaded if missing)

## Workflow

1. **Locate Raw Footage & Inspect Specs**
   - Probe resolution, fps, duration, and audio streams with `ffprobe`.
   - Default output specs unless user specifies otherwise: `1110x624` (16:9 widescreen) or `1080x1920` (9:16 vertical) at `60fps`.

2. **Transcribe & Pick Viral Dialogue (`faster-whisper`)**
   - Extract 16kHz mono WAV (`ffmpeg -vn -ac 1 -ar 16000`) and run `faster-whisper` with `word_timestamps=True` to get exact word-level timestamps.
   - Keep the dialogue take **continuous and uncut** (zero jump cuts on the speaker's face) so every word comes naturally from their mouth.
   - Export `dlg_continuous.wav` with generous pre/post handles (`>= 9s` before, `>= 15s` after) so the user can extend or trim freely in DaVinci Resolve.

3. **Scout Montage Shots (`ffmpeg` Contact Sheet)**
   - Sample keyframes across the raw clip into a tiled contact sheet (`tile=5x6`) and visually inspect with `read_file` to pick 7–9 high-contrast, non-duplicate montage shots.

4. **Fetch Music & Beat Map (`yt-dlp` + `librosa`)**
   - Search and download the requested/matching track as 48kHz WAV via `yt-dlp`.
   - Run `librosa.beat.beat_track` to extract exact beat timestamps and align the dialogue-to-montage drop to a strong beat.

5. **Editorial Captions (Open Sans + Golden Ratio)**
   - **Font:** `Open Sans` only (`~/Library/Fonts/OpenSans.ttf`), tight negative tracking (`Spacing = -1.2`), zero glow, zero outline, zero background box.
   - **Hierarchy & Rhythm:** Max **1–3 words** per caption; crisp white (`#FFFFFF`) on focal words, muted silver-gray (`#BCB8B2`) on lead-ins.
   - **Placement (Never on Face):** Anchor to Golden Ratio / Rule of Thirds (`0.382 * W` right-aligned when subject is on right; `0.618 * W` left-aligned when subject is on left).
   - Skip captions entirely if the user requests no captions.

6. **Render MP4 + Export Editable DaVinci Resolve XML**
   - Run `scripts/pipeline.py` (or adapt it for custom shots/timings):
     - Smooth velocity ramps on montage shots (`setpts` ease-in/out + `minterpolate=fps=60:mi_mode=blend`).
     - Dynamic `sidechaincompress` music ducking under dialogue in the MP4.
     - FCP7 XML (`xmeml version="4"`) with `file://` URLs, `60fps` sequence & `in`/`out` timebase, `V1` linked to original raw footage (ending with `REPLACE_ME_Last_Clip`), `V2` native `Text` titles, `A1` handle-padded `dlg_continuous.wav`, and `A2` unlocked `song.wav` (no locked volume keyframes).

## Quick Run
```bash
python3 scripts/pipeline.py \
  --raw "/path/to/raw.mp4" \
  --song-url "https://www.youtube.com/watch?v=..." \
  --dlg-start 2959.35 --dlg-dur 19.00 \
  --shots 689.5,1769.5,2489.0,3569.5,149.5,2669.0,3389.5,3929.5,4109.5 \
  --width 1110 --height 624 --fps 60 \
  --out-dir ./output
```
