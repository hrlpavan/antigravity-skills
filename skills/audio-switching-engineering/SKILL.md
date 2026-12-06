---
name: audio-switching-engineering
description: >-
  Switch cleanly from one audio track to another (dialogue, music, SFX) without
  clipping, loudness jumps, or stereo-vs-mono jarring, based on Editing
  Explained's "The Psychology behind Perfect Audio" (v_64bga1RWg). Covers -6 dBFS
  headroom, -1 dBFS peak ceiling, -14 LUFS delivery, mono-vs-stereo switching,
  track-level noise reduction, frequency-zone matching, and ffmpeg crossfade
  scripts. Use whenever the user invokes /audio-switching-engineering or asks
  how to transition/switch cleanly between two audio clips.
---

# Audio Switching & Sound Engineering (`/audio-switching-engineering`)

Cleanly switch from **Audio A** to **Audio B** (dialogue ↔ music ↔ SFX) without clipping, jarring volume jumps, or ear fatigue, distilled from *The Psychology behind Perfect Audio* (`https://youtu.be/v_64bga1RWg`).

For the full lecture breakdown (wavelength/frequency/amplitude, sample rate, bit depth, bitrate, and Adobe Podcast workflow), read [references/psychology-of-perfect-audio.md](./references/psychology-of-perfect-audio.md).

---

## 1. The 5 Golden Rules for Switching Audio

1. **Match Levels & Protect Headroom (`-6 dBFS` / `-1 dBFS` / `-14 LUFS`)**:
   - **Edit Level**: Target **`-6 dBFS`** average inside your timeline/mixer (never touch `0 dBFS`—even `1 ms` at `0 dBFS` causes audible clipping).
   - **Peak Ceiling**: Always cap peaks at **`-1.0 dBFS`** before switching or exporting.
   - **Final Delivery**: Normalize final mixes to **`-14 LUFS`** for YouTube, Instagram, and web.
2. **Mono for Dialogue, Stereo for Music/SFX**:
   - Convert all **talking-head / vocal dialogue** tracks to **Mono** so left/right headphone levels stay centered.
   - Keep **music, ambience, and SFX** in **Stereo**. When switching from Mono Dialogue → Stereo Music (or back), use a **2-keyframe volume ramp** or **`200–400 ms` equal-power crossfade** so the stereo width opens smoothly.
3. **Never Hard-Cut Loud Transients (Use 2-Keyframe Ramps)**:
   - Place **2 keyframes** at every switch point (dip/fade out Audio A, ramp in Audio B) to prevent clicks, pops, and sudden headroom spikes.
4. **Track-Level Noise Reduction (Never Clip-Level)**:
   - Apply Voice Isolation / Noise Reduction at the **Track** level—not per clip—so the noise floor is estimated once across the whole track instead of pulsing/hissing at every cut.
5. **Codec Rule (`.wav` Between Tools, `.mp3` for Upload)**:
   - Use **`48 kHz` / `24-bit` (or `32-bit float`) `.wav`** whenever passing audio between NLEs/DAWs/AI cleaners (e.g. Adobe Podcast). Export `.mp3` only for final platform delivery.

---

## 2. Frequency Chart for Seamless Audio Matching

When Audio A and Audio B clash or sound muffled across a switch, shape them by band:

| Frequency Band | Acoustic Role | Switching / Cleanup Move |
| :--- | :--- | :--- |
| **`20–60 Hz`** | Rumble & Deep Sub | High-pass dialogue above `80 Hz`; reserve this band for music sub-bass. |
| **`100–8,000 Hz`** | Male Vocal Range | Primary body & articulation for male speech/vocals. |
| **`100–10,000 Hz`** | Female Vocal Range | Extended upper harmonics for female speech/vocals. |
| **`250–500 Hz`** | Boxiness / Muddiness | Cut `-2` to `-4 dB` if muffled or boxy when switching to a new mic/track. |
| **`2,000–4,000 Hz`** | Vocal Clarity | Gentle boost (`+1.5 dB`) for speech intelligibility; dip on competing music during dialogue. |
| **`4,000–6,000 Hz`** | Sharpness / Presence | Gently push `+1.5–2.5 dB` after AI noise-reduction (e.g. Adobe Podcast) to restore crispness. |
| **`10,000–20,000 Hz`** | Air & Whoosh/Siss SFX | Keep air/whoosh transition SFX here so they glide *over* vocals without masking clarity. |

---

## 3. Automated Audio Switcher (`scripts/switch_audio.py`)

Use [scripts/switch_audio.py](./scripts/switch_audio.py) to normalize two audio files to `-14 LUFS` / `-1.0 dBTP` ceiling, optionally force dialogue to Mono, and switch cleanly from Audio A to Audio B with an equal-power crossfade:

```bash
python3 scripts/switch_audio.py \
  --in-a dialogue.wav \
  --in-b music_drop.wav \
  --a-mono \
  --crossfade-ms 300 \
  --out switched_master.wav
```
