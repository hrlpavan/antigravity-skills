---
name: mitraz-beat-producer
description: >-
  Create MITRAZ-style Indian Indie-Pop / Afro-R&B / Lo-Fi Soul background music
  (modeled on Nadiyon Sa, Akhiyaan, Gulaab, Saajna) with 92-100 BPM Afro-bounce
  percussion, warm 7th/9th Rhodes pads, signature synth-brass counter-melodies,
  deep sub-bass, and GarageBand-ready Type 1 SMF1 MIDI generation. Use whenever
  the user invokes /mitraz-beat-producer or asks for MITRAZ-style beats or
  background music.
---

# MITRAZ Beat Producer

Produces **MITRAZ-style background music**—warm, water-like Indian Indie-Pop / Afro-R&B / Lo-Fi Soul instrumentals modeled on *Nadiyon Sa* (`r6LNuLH4skg`) and MITRAZ's catalog ([references/mitraz-sonic-dna.md](./references/mitraz-sonic-dna.md)).

## 1. Signature Sound Blueprint
- **Tempo**: `92–100 BPM` (default `96 BPM`).
- **Harmony**: Lush 4-bar minor 9th / major 7th progressions (e.g., `Dm9 – Bbmaj7 – Gm9 – A7`), low-passed around `2.5 kHz` so vocals sit cleanly on top.
- **5-Layer Track Stack**:
  1. `Warm Rhodes Chords` — Electric Piano / Lo-Fi Pad (`LPF ~2.5 kHz`, soft attack).
  2. `Synth Brass Hook` — Warm detuned analog brass/horn counter-melody (Intro, Choruses, Post-Chorus, Outro).
  3. `Organic Guitar Pluck` — Clean acoustic/electric arpeggio panned gently L/R in verses & choruses.
  4. `Deep Sub Bass` — Smooth sine/triangle sub locking to chord roots with turnaround 5th slides.
  5. `Afro-RnB Drums & Shaker` — Pillowy kick, syncopated rimshot (`2 & 4` + `& of 3`), and swung 16th-note shaker.

## 2. Generate & Launch in Apple GarageBand
Run [scripts/mitraz_beat_builder.py](./scripts/mitraz_beat_builder.py) to emit a **Type 1 SMF1 multitrack `.mid`** (with `set_tempo` on Track 0 and 5 named instrument tracks):

```bash
python3 scripts/mitraz_beat_builder.py --out mitraz_beat.mid --bpm 96 --transpose 0
```

Then open directly in Apple GarageBand (or pair with `/garageband-backend-engineer`):
```bash
osascript -e 'tell application "GarageBand" to activate'
osascript -e 'tell application "Finder" to open (POSIX file "'"$(pwd)/mitraz_beat.mid"'" as alias) using application file id "com.apple.garageband10"'
```

## 3. GarageBand Patch Mapping
Once imported into GarageBand, assign each MIDI track to:
- **Warm Rhodes Chords** → *Vintage Electric Piano* (Classic Suitcase / Warm EP + low-pass EQ at `2.5 kHz`).
- **Synth Brass Hook** → *Synth Brass* / *Analog Horn Pad* (gentle chorus + `Master Echo` send).
- **Organic Guitar Pluck** → *Acoustic Guitar* or *Clean Electric* (soft pluck, slight L/R pan).
- **Deep Sub Bass** → *Deep Sub Bass* / *Liverpool Bass* (HPF `30 Hz`, LPF `160 Hz`).
- **Afro-RnB Drums & Shaker** → *SoCal* / *Boutique 808* / *Percussion* kit (swap snare for **Rimshot**).
