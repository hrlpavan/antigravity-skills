---
name: garageband-audio-engineering
description: >-
  Apple GarageBand (macOS) audio engineering workflow covering session setup,
  gain staging, subtractive/tonal EQ, compression, bus/send reverb and delay,
  volume automation, and clean export/bounce settings for music, vocals, and
  video audio. Use whenever the user invokes /garageband-audio-engineering or
  asks for GarageBand mixing, mastering, or audio engineering guidance.
---

# Apple GarageBand — Audio Engineering

Structured mixing and audio engineering workflow for **Apple GarageBand (macOS)**.

When the user invokes `/garageband-audio-engineering`:
- Ask what they are working on (vocals/dialogue, full beat/instrumental, podcast, or video audio mix) if not specified, or jump straight to the relevant stage below.

## 1. Session & Gain Staging
- **Sample Rate / Export Target**: Match your destination (for video/DaVinci Resolve, export `WAV` or `AIFF` at `48 kHz` / `24-bit` when converting or importing; GarageBand projects run at `44.1 kHz` internally).
- **Clean Gain Staging**:
  - Keep individual track peaks around **`-12 dBFS` to `-6 dBFS`** before hitting the Master Track.
  - Use **Region Gain / Clip Gain** or a pre-fader utility/EQ gain stage so the channel faders sit near `0 dB` with fine resolution.
  - Ensure the **Master Track** never clips (`0 dBFS` ceiling; aim for `-3 dBFS` to `-1 dBFS` headroom before final limiting).

## 2. Core Channel Strip Order (Smart Controls → Plug-ins)
In **Smart Controls (`B`) → Plug-ins**, order processing cleanly:
1. **Noise Gate** (optional, for noisy mics/dialogue) — set threshold just above room noise floor with smooth release.
2. **Channel EQ (Subtractive)**:
   - High-pass filter (HPF): `80–100 Hz` for vocals/dialogue, `30–40 Hz` for bass/kick, `120+ Hz` for guitars/synths/pads to clear low-end mud.
   - Cut boxy mud around `200–350 Hz` (`-2` to `-4 dB` narrow-to-medium Q) and harshness around `2.5–4 kHz` if fatiguing.
3. **Compressor**:
   - **Vocals / Dialogue**: Ratio `3:1 – 4:1`, Attack `10–20 ms`, Release `60–120 ms`, aim for `3–6 dB` gain reduction on peaks.
   - **Drums / Percussive**: Slower Attack (`20–35 ms`) to preserve transient punch, faster Release (`50–80 ms`).
   - **Auto Gain**: Turn **Off** and match output level manually so you aren't fooled by loudness.
4. **Channel EQ (Tonal / Air)**:
   - Gentle high-shelf boost (`+1.5` to `+3 dB` above `10–12 kHz`) for vocal air/clarity if needed.

## 3. Space & Depth (Master Echo / Master Reverb Sends)
- Prefer **Track Sends** (`Ambience` / `Reverb` / `Echo` knobs in Smart Controls) over inserting heavy 100%-wet reverbs directly on every track.
- Keep **kick, sub-bass, and lead dialogue** mostly dry; send melodic elements, snares, and backing vocals to shared space for cohesion.

## 4. Automation (`A`)
- Press **`A`** to open Track Automation.
- Automate **Volume** rides on lead vocals/dialogue (`±1–3 dB`) before relying solely on heavy compression.
- Automate **Master Volume** or **Track Mute/Pan** for clean intros, drops, and fade-outs.

## 5. Master Track & Export / Bounce
- **Master Track Plug-ins**:
  - Gentle **Visual EQ** (`±1 dB` broad tilt only if needed).
  - **Limiter** at the end of the chain: `Output Level` / ceiling at **`-1.0 dBFS`** to prevent inter-sample clipping.
- **Share → Export Song to Disk...**:
  - Choose **`WAV` or `AIFF` (Uncompressed 24-bit)** for video editing or external mastering; **`AAC / MP3 (256–320 kbps)`** for direct web/social sharing.
  - Uncheck *Normalize* if you already set your Master Limiter ceiling, so GarageBand preserves your exact dynamics and headroom.

## 6. Official Apple Guide & Backend References
- **Official Apple GarageBand for Mac User Guide** (Groove Track, Flex Time, Smart Controls, Audio Units, EQ, Master Track, Automation, Audio/MIDI & Advanced Export settings, Shortcuts): [references/apple-garageband-mac-user-guide.md](./references/apple-garageband-mac-user-guide.md).
- **Backend & File Architecture** (`.band` bundles, `ProjectData`, `.plist`, `.wav`/`.aif`/`.caf`/`.mid`, `.component` Audio Units): [references/garageband-backend-architecture.md](./references/garageband-backend-architecture.md).
