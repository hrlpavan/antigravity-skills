---
name: anyma-remix
description: >-
  Transform any vocal, acapella stem, or melody into an Anyma / Afterlife-style
  melodic techno remix (124-126 BPM, F/F#/G minor, tuned 48-52 Hz kick, dual-layer
  sub + sidechained Reese mid-bass, 7-voice unison saw pluck lead, and cinematic
  breakdown/drop structure). Use whenever the user invokes /anyma-remix or asks
  for an Anyma / Afterlife melodic techno remix.
---

# Anyma Melodic Techno Remix (`/anyma-remix`)

Transforms any vocal or song into an **Anyma / Afterlife-style melodic techno remix** (`124–126 BPM`). For the full discography anchors and REA reverse-engineering details, read [references/anyma-sonic-blueprint.md](./references/anyma-sonic-blueprint.md).

## 1. Anyma Production Constants
- **Tempo & Key**: `124–126 BPM` (`4/4`), default `Fmin` / `F#min` / `Gmin`. Kick tuned to `48–52 Hz`.
- **Dual-Layer Bass**: Mono sine sub (`30–65 Hz`) + detuned Reese/Saw mid-bass (`80–350 Hz`) with 1/16th sidechain pumping against the 4/4 kick.
- **Iconic Lead**: 2 saw oscillators, 7-voice unison (`0.12` detune), 24 dB LPF (`420 ms` envelope decay, macro-automated open in build), `4.5 s` plate reverb (`20 ms` pre-delay) sidechained to transient.
- **Viral Structure (`2:45`)**:
  - `0:00–0:30`: Atmospheric intro, filtered vocal echoes, rolling sub.
  - `0:30–1:00`: Vocal crescendo, snare roll pitch climb, rising noise cutoff.
  - `1:00–1:30`: **Drop 1** — 126 BPM Afterlife kick + rolling saw bass + vocal hook.
  - `1:30–2:15`: Ethereal breakdown + cinematic brass chord swells.
  - `2:15–2:45`: **Main Drop** — Full 7-voice supersaw pluck lead with open cutoff.

## 2. Run Remix Pipeline
```bash
python3 scripts/anyma_remix_engine.py --input path/to/vocal_or_song.wav --bpm 126 --key Fmin
```
- Pairs with `/vocal-clone-singers` or `/singer-<name>` to supply the lead vocal, `/garageband-backend-engineer` for multitrack MIDI/stems, and `/garageband-audio-engineering` for final `-1.0 dBFS` bounce.
