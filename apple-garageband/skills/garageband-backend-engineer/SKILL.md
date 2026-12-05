---
name: garageband-backend-engineer
description: Architect and automate Apple GarageBand timelines and backend audio pipelines using Python, Standard MIDI (SMF1), XML Plists, and Core Audio asset orchestration.
---

# GarageBand Backend Engineering & Timeline Automation Skill

This skill guides an autonomous AI agent (Google Antigravity / Coding Agent) to programmatically generate, assemble, and inject arrangement timelines directly into Apple GarageBand (`.band`) workflows without manual GUI clicking.

---

## 1. Context & Architectural Reality

In professional NLEs like DaVinci Resolve or Final Cut Pro, timelines can be manipulated via FCPXML/OTL scripts. In Apple GarageBand:
* **The `.band` container** is an Apple Package Directory storing serialized state (`ProjectData`), binary/XML Property Lists (`.plist`), and media assets (`Media/`).
* **Direct UI injection** without reverse-engineering encrypted binary object graphs is reliably executed via **Type 1 Multi-Track Standard MIDI (SMF1)** combined with **Core Audio Containers (`.caf`, `.aif`, `.wav`)** and **AppleScript / Core MIDI virtual pipelines**.

### The Triad Pipeline
```text
[ Agentic Script / Python Backend ]
       │
       ├──> 1. Algorithmic Composition (Chords, Leads, Sub-Bass) -> SMF1 Multitrack (.mid)
       ├──> 2. Stem & Sample Processing (Drums, FX, Risers) -> 24-bit 44.1kHz (.wav / .caf)
       └──> 3. Native Injection Engine -> GarageBand Timeline / Bundle Assembly
```

---

## 2. Core Operational Rules for the Agent

When tasked with generating a song timeline for GarageBand:
1. **Never generate flat single-track MIDI:** Always construct **Type 1 Multitrack MIDI** (`mido` or `pretty_midi` in Python) where each musical voice (Piano Chords, Lead 1, Lead 2 Detune, Sub-Bass, Pluck) exists on its own distinct track index with explicit MIDI channel and track name meta-events.
2. **Deterministic Quantization:** Align all generated note events to standard BPM delta ticks ($480$ or $960$ PPQ).
3. **Core Audio Asset Standards:** When rendering audio loops or stems, output strictly to Linear PCM uncompressed $24$-bit, $44.1\text{ kHz}$ stereo `.wav` or Apple `.caf`.
4. **Metadata Preservation:** Always inject tempo meta-messages (`set_tempo`) into the conductor track (Track 0) to ensure GarageBand triggers the *"Import tempo information?"* dialog upon timeline drag.

---

## 3. Reference Implementation: Python Multitrack Timeline Generator

When building backend scripts to produce Alan Walker / EDM-style multi-layered timelines, implement the following Python generator:

```python
"""
garageband_timeline_builder.py
Generates an Alan Walker style multi-track project ready for GarageBand import.
"""

import mido
from mido import Message, MetaMessage, MidiFile, MidiTrack


def create_tempo_track(bpm: int = 90, ticks_per_beat: int = 480) -> MidiTrack:
  track = MidiTrack()
  track.append(MetaMessage("track_name", name="Conductor / Tempo", time=0))
  track.append(
      MetaMessage("set_tempo", tempo=mido.bpm2tempo(bpm), time=0)
  )
  track.append(
      MetaMessage(
          "time_signature", numerator=4, denominator=4, clocks_per_click=24
      )
  )
  return track


def add_chord_progression(
    track: MidiTrack, chords: list, duration_beats: int = 4
):
  ticks = duration_beats * 480
  for chord in chords:
    # Note on
    for pitch in chord:
      track.append(
          Message("note_on", note=pitch, velocity=85, time=0, channel=0)
      )
    # Note off
    first = True
    for pitch in chord:
      t = ticks if first else 0
      track.append(
          Message("note_off", note=pitch, velocity=64, time=t, channel=0)
      )
      first = False


def add_walker_lead(track: MidiTrack, melody_notes: list):
  """Injects syncopated 16th-note lead melody with high velocity."""
  step = 120  # 16th note at 480 PPQ
  for pitch in melody_notes:
    if pitch == 0:  # Rest
      track.append(
          Message("note_off", note=60, velocity=0, time=step, channel=1)
      )
    else:
      track.append(
          Message("note_on", note=pitch, velocity=105, time=0, channel=1)
      )
      track.append(
          Message("note_off", note=pitch, velocity=64, time=step, channel=1)
      )


def generate_song_package(output_path: str = "alan_walker_timeline.mid"):
  mid = MidiFile(type=1, ticks_per_beat=480)

  # 1. Conductor Track
  conductor = create_tempo_track(bpm=90)
  mid.tracks.append(conductor)

  # 2. Main Piano Chords (Keyscape layer in A minor / F - C - G - Am)
  chord_track = MidiTrack()
  chord_track.append(
      MetaMessage("track_name", name="Keyscape Piano Chords", time=0)
  )
  # F major, C major, G major, A minor (in root/inversion MIDI pitches)
  chords = [
      [53, 60, 65],  # F3, C4, F4
      [48, 60, 64],  # C3, C4, E4
      [55, 59, 62],  # G3, B3, D4
      [57, 60, 64],  # A3, C4, E4
  ]
  add_chord_progression(chord_track, chords * 2, duration_beats=4)
  mid.tracks.append(chord_track)

  # 3. Signature Walker Lead (Nexus/Serum Squirly lead layer)
  lead_track = MidiTrack()
  lead_track.append(
      MetaMessage("track_name", name="Walker Squirly Lead 1", time=0)
  )
  # Melody notes
  melody = [69, 72, 76, 74, 72, 71, 67, 69] * 4
  add_walker_lead(lead_track, melody)
  mid.tracks.append(lead_track)

  # 4. Detuned Saw Layer (Sylenth1 / Vital Layer)
  layer_track = MidiTrack()
  layer_track.append(
      MetaMessage("track_name", name="Lead Layer Supersaw", time=0)
  )
  # Octave up (+12)
  melody_up = [n + 12 if n > 0 else 0 for n in melody]
  add_walker_lead(layer_track, melody_up)
  mid.tracks.append(layer_track)

  # 5. Sub-Bass Track
  bass_track = MidiTrack()
  bass_track.append(MetaMessage("track_name", name="Sub Bassline", time=0))
  bass_notes = [[41], [36], [43], [45]]  # F1, C1, G1, A1
  add_chord_progression(bass_track, bass_notes * 2, duration_beats=4)
  mid.tracks.append(bass_track)

  mid.save(output_path)
  print(f"[+] Multi-track timeline exported successfully: {output_path}")


if __name__ == "__main__":
  generate_song_package()
```

---

## 4. macOS Direct Integration & AppleScript Injection

To bridge the gap between Antigravity terminal execution and macOS GarageBand without touching the mouse, invoke the following automation recipe:

### Triggering GarageBand Timeline Ingestion
```bash
# 1. Generate the timeline assets via Python
python3 garageband_timeline_builder.py

# 2. Open or focus GarageBand via CLI
osascript -e 'tell application "GarageBand" to activate'

# 3. Prompt user/auto-import to current project
osascript <<EOF
tell application "Finder"
    set midiFile to POSIX file "$(pwd)/alan_walker_timeline.mid" as alias
    open midiFile using application file id "com.apple.garageband10"
end tell
EOF
```

---

## 5. Reverse Engineering `.band` Packages for Direct File Assembly

When the agent needs to assemble an entire `.band` bundle programmatically from scratch:

1. **Initialize the Directory Skeleton:**
   ```bash
   mkdir -p "GeneratedSong.band/Media"
   mkdir -p "GeneratedSong.band/Alternatives/000"
   ```
2. **Emit the Document Plist (`Alternatives/000/DisplayState.plist`):**
   Use Python's `plistlib` module to serialize timeline zoom, tempo grid, and active track states.
3. **Stage Core Audio Assets:**
   Copy `.wav` or `.caf` drum hits directly into `GeneratedSong.band/Media/`.

---

## 6. Agent Evaluation Checklist
Before declaring a backend GarageBand generation complete, verify:
* [ ] Is the generated MIDI file **Type 1** (`mid.type = 1`)? (Type 0 merges everything into 1 track and ruins the timeline).
* [ ] Does Track 0 contain the `set_tempo` meta message?
* [ ] Are track names explicitly declared via `MetaMessage('track_name', ...)`?
* [ ] Are audio files rendered to $44.1\text{ kHz}$ or $48\text{ kHz}$ uncompressed PCM?