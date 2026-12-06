---
name: music-emotion-psychology
description: >-
  Design emotionally devastating, love-driven, and psychologically resonant
  songs by translating neuroscience, attachment psychology, breath physiology,
  and film emotion theory into BPM, chord progressions, motifs, arrangement
  contrast, and GarageBand-ready MIDI/mix blueprints. Use whenever the user
  invokes /music-emotion-psychology or asks how to make music feel deeply
  emotional, romantic, nostalgic, or impactful—especially before building a
  track in Apple GarageBand.
---

# Music, Love & Psychology — Emotional Composition Blueprint

Turn **emotion, love, desire, heartbreak, and psychological storytelling** into concrete musical decisions, then hand off directly to **`/garageband-backend-engineer`** (SMF1 multitrack MIDI + 24-bit stems) and **`/garageband-audio-engineering`** (mix & master).

For the full 8-video research synthesis (Lisa Feldman Barrett, Andrew Huberman, StudioBinder, Film Editing Pro, Skye C. Cleary, Dr. Sweta Adatia, Vaishnavi Menon, Queen), see [references/source-synthesis.md](./references/source-synthesis.md).

---

## 1. The 5-Step Emotional Songwriting & Arrangement Workflow

When the user asks to create or elevate an emotional/love song, execute these 5 steps in order:

### Step 1: Pick the Emotional Target & "Key Moment"
- Define the **primary emotional state** and **one single Key Moment** (4–8 bars in the final chorus, bridge drop, or outro) that the entire track exists to land.
- Pick a **philosophical/psychological lens** for lyrics and melody:
  - *Longing / Wholeness* (Plato) — yearning intervals (maj7, sus2, add9, unresolved 4th/6th)
  - *Yearning / Desire* (Dopamine pursuit) — rhythmic pulse + rising harmonic tension
  - *Safety / Intimacy* (Oxytocin / Attunement) — warm mid-range (`150–400 Hz`), steady heartbeat tempo, unhurried layering
  - *Bittersweet Attachment / Loss* (Recontextualized memory) — familiar motif returning over a darker/IVm chord
  - *Authentic Love / Transcendence* (Beauvoir / Renewal) — open voicings, soaring octave lift, wide stereo bloom

### Step 2: Build the Runway (Gradual Layered Bonding)
- **Never blow your loudest, widest elements in Bar 1.** Real emotional bonding is gradual and layered:
  - **Intro / Verse 1**: Sparse, intimate, dry/close (`1–2` instruments + breathy/close lead). Establish a **consistent tonal baseline** so later contrast hits hard.
  - **Pre-Chorus**: Introduce the **Autonomic See-Saw**—subtle pulse, rising filter/riser, tighter rhythmic subdivisions to shift from calm safety into alert anticipation.
  - **Chorus 1**: Deliver controlled warmth—don't hit 100% density yet if the **Key Moment** is in the Final Chorus/Bridge.

### Step 3: Engineer Prediction Error & Recontextualized Repetition
- **The brain constructs emotion from predictions**:
  - Repeat a simple **3–5 note motif** or **4-chord loop** in Verse 1 when the mood is warm/hopeful.
  - Bring that **exact motif** back in the Bridge or Final Chorus with a **recontextualized twist** (e.g., drop the drums, swap `IV` → `iv` minor, shift up an octave, or strip to solo piano + vocal). The listener's brain re-evaluates the familiar memory in a new emotional light.

### Step 4: Shape Physiology (Tempo, 1:2 Breath Phrasing & Hum Resonance)
- **Heartbeat & Autonomic Synchronization**:
  - `60–75 BPM`: Resting/intimate heartbeat (oxytocin warmth, vulnerability, late-night confession).
  - `85–102 BPM`: Walking/yearning pulse (nostalgia, longing, emotional pop/EDM like Alan Walker).
  - `118–128 BPM`: Elevated arousal (dopamine rush, euphoria, cathartic release).
- **1:2 Tension-to-Release Phrasing** (vagus-nerve / parasympathetic exhale):
  - Pair **short tension builds** (e.g., 2-beat or 4-beat swell/inhale) with **longer warm decays/resolutions** (4-beat or 8-beat sustain/exhale) in pad envelopes, reverb tails, and vocal phrasing.
- **Warm Humming-Range Core (`150–400 Hz`)**: Keep cello, warm piano body, or vocal chest resonance present in intimate sections so the track feels physically soothing before the high-frequency bloom hits.

### Step 5: Weaponize Contrast & Silence Before the Drop
- **Accelerate before slowing down**: Tighten rhythmic hits (16th-note hats/snare roll or rising pitch) right before the Key Moment, then **drop to 0.5–1.5 beats of near-silence** (leaving only a reverb tail or room-tone character sound like rain/breath/vinyl), and **linger** on long sustained notes when the Key Moment lands so the listener has space to project their own life onto the music.

---

## 2. Emotion-to-Music & GarageBand Translation Matrix

| Emotional Target | Neuro / Psych Driver | BPM | Mode / Chords | Arrangement & Mix Cue (GarageBand) |
| :--- | :--- | :--- | :--- | :--- |
| **Deep Intimacy / Safe Love** | Oxytocin, parasympathetic calm | `64–74` | Major / `I – V/7 – vi – IV` (add9, maj7) | Close dry piano/vocal, low-passed pad (`<1.2 kHz`), gentle `Master Reverb` send, zero harsh `3 kHz` bite. |
| **Yearning / Unspoken Desire** | Dopamine, autonomic see-saw | `86–98` | Minor / `vi – IV – I – V` or `i – VI – III – VII` | Syncopated 16th-note pluck/lead, muted heartbeat kick, filter sweep automating open into chorus. |
| **Heartbreak / Bittersweet Memory** | Recontextualized repetition, grief | `72–88` | Minor + borrowed `iv` (`IV → iv → I`) | Strip drums on bridge, return Verse 1 motif over `iv` chord, automate `Master Echo` throw on final word. |
| **Cathartic Release / Triumph** | High-arousal resolution, contrast | `90–124` | Minor → Relative Major lift | 1-bar silence/breath before drop, octave-doubled supersaw/strings, wide pan + sub-bass (`F1–A1`) anchor. |

---

## 3. Handoff to Apple GarageBand Skills

Once the emotional blueprint is locked:
1. **Generate the Multitrack MIDI & Stems** → invoke **`/garageband-backend-engineer`** to build the Type 1 SMF1 `.mid` (Conductor tempo track + separate voice tracks: Piano Chords, Motif Lead, Octave Layer, Sub-Bass) and `24-bit / 44.1 kHz` WAV/CAF textures.
2. **Mix & Shape Dynamics** → invoke **`/garageband-audio-engineering`** to apply subtractive EQ, un-rushed compression, Reverb/Echo sends, volume automation (`A`) for the runway/contrast arc, and `-1.0 dBFS` Master Limiter bounce.
