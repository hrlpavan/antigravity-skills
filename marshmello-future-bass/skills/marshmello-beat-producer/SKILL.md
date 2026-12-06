---
name: marshmello-beat-producer
description: >-
  Create Marshmello-style Future Bass and Melodic Trap-Pop instrumentals
  (modeled on Alone ALZHF5UqnU4, Happier, Friends, Silence) with 142 BPM
  half-time trap drums, bright bell plucks, CC11-wobbled supersaw chords,
  pitched vocal-chop drop melodies, and 808 sub-bass as GarageBand-ready
  Type 1 SMF1 MIDI. Use whenever the user invokes /marshmello-beat-producer
  or asks for a Marshmello-style beat or Future Bass drop.
---

# Marshmello Beat Producer (`/marshmello-beat-producer`)

Recreates **Marshmello's iconic Future Bass / Melodic Trap-Pop sound** modeled on *Alone* (`https://youtu.be/ALZHF5UqnU4`). For full arrangement and harmonic details, read [references/marshmello-sonic-dna.md](./references/marshmello-sonic-dna.md).

## 1. Signature Sound Blueprint
- **Tempo**: `142 BPM` (`4/4`, half-time `71 BPM` feel—snare hits on beat 3).
- **Harmony**: Bright nostalgic major / relative-minor progressions (`Gmaj7 – A – Bm7 – F#m`).
- **5-Layer Track Stack**:
  1. `Bright Bell Pluck` — Toy-piano / bell arpeggio in Intro, Verse, Drop 2, and Outro.
  2. `Supersaw Future Chords` — Wide detuned supersaws with `CC11` `1/8` wobble & kick-ducking.
  3. `Pitched Vocal Chop Lead` — Syncopated, formant-shifted vocal chop hook in Drops 1 & 2.
  4. `808 Sub Bass` — Clean 808/sine sub locked to kick & chord roots.
  5. `Half-Time Trap Drums` — Kick (`1` & `& of 2`), snappy beat-3 snare, `16th/32nd` hi-hat rolls, and accelerating build snares.

## 2. Generate & Launch in Apple GarageBand
Run [scripts/marshmello_beat_builder.py](./scripts/marshmello_beat_builder.py):

```bash
python3 scripts/marshmello_beat_builder.py --out marshmello_alone_style.mid --bpm 142 --transpose 0
```

Open directly in Apple GarageBand:
```bash
osascript -e 'tell application "GarageBand" to activate'
osascript -e 'tell application "Finder" to open (POSIX file "'"$(pwd)/marshmello_alone_style.mid"'" as alias) using application file id "com.apple.garageband10"'
```

## 3. GarageBand Patch Mapping
- **Bright Bell Pluck** → *Toy Piano* / *Bell Synth* / *Bright Pluck*
- **Supersaw Future Chords** → *Anthem Lead* / *EDM Supersaw* (HPF `120 Hz`, `CC11` wobble active)
- **Pitched Vocal Chop Lead** → *Vocal Synth* / *Formant Lead* (or drop pitched-up `/singer-ariana` / `/singer-lisa` chops)
- **808 Sub Bass** → *808 Bass* / *Deep Sub* (mono, LPF `140 Hz`)
- **Half-Time Trap Drums** → *Trap Door* / *Atlanta* / *Boutique 808* kit
