---
name: make-great-music
description: >-
  Master music-creation orchestrator that combines all `/` skills in this repo
  (/music-emotion-psychology + /mitraz-beat-producer + /garageband-backend-engineer
  + /garageband-audio-engineering) to take a raw feeling, story, or vibe from
  psychological blueprint to GarageBand-ready multitrack MIDI, audio stems, and
  mix/master recipe. Use whenever the user invokes /make-great-music or wants to
  combine multiple music/audio `/` skills.
---

# Make Great Music — Multi-Skill `/` Orchestrator

Combines every music and audio `/` skill in `antigravity-skills` into one end-to-end production pipeline.

## Available `/` Music & Video Commands

| `/` Command | Role in the Pipeline |
| :--- | :--- |
| **`/music-emotion-psychology`** | Emotional target, 8-bar Key Moment, gradual layered Runway, 1:2 breath phrasing, and recontextualized motif theory. |
| **`/mitraz-beat-producer`** | MITRAZ-style Indian Indie-Pop / Afro-R&B / Lo-Fi Soul instrumental architecture (92–100 BPM, 7th/9th Rhodes, synth-brass hook, Afro perc, sub-bass). |
| **`/anyma-remix`** | Anyma / Afterlife-style Melodic Techno remix (124–126 BPM, tuned kick, sidechained Reese/sub bass, 7-voice saw pluck lead). |
| **`/marshmello-beat-producer`** | Marshmello-style Future Bass / Trap-Pop (142 BPM half-time, bright bell plucks, CC11-wobbled supersaws, pitched vocal chops, 808 sub). |
| **`/garageband-backend-engineer`** | Programmatic Type 1 SMF1 multitrack MIDI (`mido`, 480 PPQ, `set_tempo`), 24-bit WAV/CAF stems, and `osascript` injection into Apple GarageBand. |
| **`/garageband-audio-engineering`** | GarageBand Smart Controls mix chain (Gate → Subtractive EQ → Compressor → Tonal EQ), Reverb/Echo sends, Automation (`A`), and `-1.0 dBFS` Master Limiter export. |
| **`/vocal-singer-trainer`** | Train/register new Male or Female human singer skills via local `voice-clone-agent` (`F5-TTS`). |
| **`/singer-lisa`** / **`/singer-mitraz`** | Named Female/Male singer vocal clone skills that synthesize `24-bit / 44.1 kHz` vocal stems + exact GarageBand vocal chains. |
| **`/davinci-flow-fx`** *(Video)* | Turn the finished song into a Flow-style DaVinci Resolve 20 edit (`1440x1080`, `24 fps`, Optical Flow ramps, Fusion FX). |
| **`/hrl-rapid-4x3`** *(Video)* | Turn the finished song into a multi-layer `V1–V5` / `A1–A4` 60fps rapid-cut edit with 4-point look-ahead ducking. |

---

## Execution Pipeline (When Invoked)

1. **Emotional Architecture (`/music-emotion-psychology`)**:
   - Lock the **emotional target** (Oxytocin Safety, Dopamine Desire, Heartbreak/Memory, or Cathartic Release) and **Key Moment**.
   - Choose BPM, key/mode, and 1:2 tension-release phrasing.
2. **Instrumental Style Selection**:
   - If the user wants **MITRAZ / Indian Indie-Pop / Afro-R&B**, run `/mitraz-beat-producer` (`scripts/mitraz_beat_builder.py`) as the harmonic/groove foundation.
   - If they want **Cinematic / EDM / Custom**, build a custom Type 1 SMF1 generator via `/garageband-backend-engineer`.
3. **GarageBand Injection (`/garageband-backend-engineer`)**:
   - Output `type=1` `.mid` with Track 0 `set_tempo` + distinct named tracks (`Chords`, `Motif Lead`, `Hook/Brass`, `Guitar/Arp`, `Sub Bass`, `Drums`).
   - Open directly in Apple GarageBand via `osascript` and verify all checklist items (`type=1`, `set_tempo`, named tracks).
4. **Mix & Master Blueprint (`/garageband-audio-engineering`)**:
   - Provide exact GarageBand patch assignments, LPF/HPF cutoffs, compression ratios, Reverb/Echo sends, volume automation (`A`) for the emotional Runway/Contrast drop, and `-1.0 dBFS` Limiter export settings.
5. **Optional Visual Release**:
   - Offer `/davinci-flow-fx` or `/hrl-rapid-4x3` to cut a visual reel/music video synced to the bounced `WAV`.

---

## Quick Combo Prompts

- **Emotional MITRAZ Song**: `/make-great-music Use /music-emotion-psychology + /mitraz-beat-producer + /garageband-backend-engineer + /garageband-audio-engineering to build a 96 BPM heartbreak-to-acceptance track in D minor and open it in GarageBand.`
- **Full Audio + Video Release**: `/make-great-music Build the track in GarageBand, then hand off to /davinci-flow-fx for a 1440x1080 24fps Flow edit.`
