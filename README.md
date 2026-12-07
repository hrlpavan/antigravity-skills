# Antigravity Skills

Reusable [Antigravity](https://antigravity.google/) skills, music production pipelines, AI singing/voice-cloning workflows, and DaVinci Resolve video-editing tools that can be invoked with `/<skill-name>` in any workspace.

## Quick Start (Install Locally)

Clone the repository and run `./install.sh` to symlink all skills into `~/.gemini/config/skills/` so they are available globally:

```bash
git clone https://github.com/hrlpavan/antigravity-skills.git
cd antigravity-skills
./install.sh
```

> **Optional Dependencies (for local audio/MIDI/voice synthesis):**
> - Python 3.10+ with `mido`, `numpy`, `soundfile`, `librosa` (for MIDI generation, `CC11` sidechain ducking, and pitch-locking)
> - `ffmpeg` (for 24-bit / 44.1 kHz stem mastering)
> - Local `voice-clone-agent` (`F5-TTS` / `Kokoro-82M`) or `voicebox` for local neural voice cloning

---

## Top-Level Skills (`skills/`)

### Music & Voice
| Skill | Command | Description |
| :--- | :--- | :--- |
| `make-great-music` | `/make-great-music` | Master orchestrator combining `/music-emotion-psychology` + `/mitraz-beat-producer` + `/garageband-backend-engineer` + `/garageband-audio-engineering` (plus optional video handoff). |
| `audio-switching-engineering` | `/audio-switching-engineering` | Cleanly switch from one audio to another (`-6 dBFS` headroom, `-1 dBFS` peak ceiling, `-14 LUFS`, mono dialogue vs stereo music, track-level NR, and `ffmpeg` crossfade script). |
| `voicebox` | `/voicebox` | Local human voice cloning, expressive speech synthesis, and voice design via `voicebox` (Qwen3-TTS, Chatterbox Turbo, Kokoro, LuxTTS on Apple Silicon MLX/Metal). |

### Video Editing & DaVinci Resolve
| Skill | Command | Description |
| :--- | :--- | :--- |
| `davinci-flow-fx` | `/davinci-flow-fx` | DaVinci Resolve 20 Flow-style timeline setup, Optical Flow speed ramps, 5 transitions, and 4 Fusion effects. |
| `hrl-rapid-4x3` | `/hrl-rapid-4x3` | "12-hour edit" style multi-layer 4:3 (`1440x1080`, `60fps`) velocity & VFX edits (`V1–V5`, `A1–A4`) and DaVinci Resolve FCP7 XML export. |
| `flow-edit-resolve` | `/flow-edit-resolve` | Cinematic Flow-style edits (fast-slow-fast speed ramps, optical/glow/slide/echo/melt transitions, layered SFX) with DaVinci Resolve FCP7 XML timeline export. |
| `viral-velocity-editor` | `/viral-velocity-editor` | Beat-synced velocity edits from raw clips/scenepacks with Open Sans captions, sidechain audio ducking, and DaVinci Resolve FCP7 XML export. |
| `gta-deep-dive` | `/gta-deep-dive` | Long-form narrated GTA explainer video pipeline (research, footage mining, script + edit assembly to MP4). |
| `viral-gta6-shorts-autopilot` | `/viral-gta6-shorts-autopilot` | Resolve Lumvrix™ multi-agent YouTube clipper, voice clone, and DaVinci Resolve timeline workflow. |

### Agent Workflows & Publishing
| Skill | Command | Description |
| :--- | :--- | :--- |
| `hrl-goal-engine` | `/hrl-goal-engine` | Autonomous Goal Engine for long-horizon `/goal` execution with deterministic verification and backtracking. |
| `devto-safari-publish` | `/devto-safari-publish` | Publish Markdown articles to dev.to autonomously using Safari and AppleScript (`osascript`). |
| `gumroad` | `/gumroad` | Gumroad API & storefront automation. |
| `whop` | `/whop` | Build on Whop (payments, subscriptions, checkout, payouts, and Whop apps). |

---

## Sub-Niches

### Apple GarageBand ([`apple-garageband/`](./apple-garageband/README.md))
Audio engineering, mixing, and programmatic timeline assembly for Apple GarageBand:
- `garageband-audio-engineering` (`/garageband-audio-engineering`) — Session setup, gain staging, EQ, compression, sends, automation, and bounce/export workflow.
- `garageband-backend-engineer` (`/garageband-backend-engineer`) — Automate GarageBand timelines via Python, SMF1 multitrack MIDI, XML Plists, and Core Audio assets.
- `dj-production-pipeline` (`/dj-production-pipeline`) — DJ track curation, Demucs/Librosa/Basic-Pitch stem & MIDI extraction, and automated GarageBand `.wav`/`.mid`/stems export.

### Music, Love & Psychology ([`music-love-and-psychology/`](./music-love-and-psychology/README.md))
Emotional songwriting, neuroscience of love/attachment, and psychological arrangement blueprints:
- `music-emotion-psychology` (`/music-emotion-psychology`) — Translate emotion, breath physiology, and narrative contrast into BPM, harmony, motifs, and GarageBand-ready MIDI/mix blueprints.
- `songwriting-master` (`/songwriting-master`) — Publication-quality lyrics, prosody, sensory object writing, rhyme discipline, and section-by-section harmonic & melodic architecture.

### MITRAZ Indie Sound ([`mitraz-indie-sound/`](./mitraz-indie-sound/README.md))
Indian Indie-Pop / Afro-R&B / Lo-Fi Soul production modeled on MITRAZ (*Nadiyon Sa*, *Akhiyaan*, *Gulaab*):
- `mitraz-beat-producer` (`/mitraz-beat-producer`) — Generate MITRAZ-style 92–100 BPM Afro-R&B grooves, 7th/9th Rhodes chords, synth-brass hooks, deep sub-bass, and Type 1 SMF1 MIDI.

### Vocal Clone Singers ([`vocal-clone-singers/`](./vocal-clone-singers/README.md))
Male & Female human singer voice clone skills powered by local `voice-clone-agent` (`F5-TTS`) and RVC v2:
- `vocal-singer-trainer` (`/vocal-singer-trainer`) — Train/register any new male or female singer from a `5–15s` dry acapella `.wav` + transcript, with singing mechanics (registers, formants, `4.5–6.5 Hz` vibrato).
- `vocal-clone-singers` (`/vocal-clone-singers`) — 22-artist RVC v2 router (`arijit`, `kk`, `atif`, `shreya`, `sunidhi`, `dualipa`, `ladygaga`, etc.) with `RMVPE`/`Crepe` F0 extraction.
- **Female** ([`female/`](./vocal-clone-singers/female/README.md)): `singer-ariana` (`/singer-ariana`), `singer-jennie` (`/singer-jennie`), `singer-lisa` (`/singer-lisa`)
- **Male** ([`male/`](./vocal-clone-singers/male/README.md)): `singer-mitraz` (`/singer-mitraz`)

### Anyma Melodic Techno ([`anyma-melodic-techno/`](./anyma-melodic-techno/README.md))
Afterlife / Melodic Techno remix engine modeled on Anyma (*Genesys*, *Consciousness*, *Eternity*, *Say Yes To Heaven*):
- `anyma-remix` (`/anyma-remix`) — 124–126 BPM melodic techno remix with sidechained Reese/sub bass, 7-voice saw pluck lead, and Afterlife drop structure.

### Marshmello Future Bass ([`marshmello-future-bass/`](./marshmello-future-bass/README.md))
Uplifting Future Bass / Melodic Trap-Pop modeled on Marshmello (*Alone* `ALZHF5UqnU4`, *Happier*, *Friends*):
- `marshmello-beat-producer` (`/marshmello-beat-producer`) — 142 BPM half-time Future Bass MIDI builder with bright bell plucks, `CC11`-wobbled supersaws, pitched vocal chops, 808 sub, and trap hi-hat rolls.

---

## Singing & MIDI Utility Scripts (`scripts/`)
- [`scripts/build_singing_and_ducked_midi.py`](./scripts/build_singing_and_ducked_midi.py) — Injects `CC11` Expression sidechain ducking curves into Type 1 MIDI files and applies `librosa.yin` pitch-locking, chest/mixed/head register shaping, `5.4 Hz` vibrato, and legato phrasing to 24-bit / 44.1 kHz vocal stems.
- [`scripts/sing_emotional_song.py`](./scripts/sing_emotional_song.py), [`scripts/sing_natural_song.py`](./scripts/sing_natural_song.py), [`scripts/generate_human_vocal.py`](./scripts/generate_human_vocal.py), [`scripts/run_f5_clone_to_agb.py`](./scripts/run_f5_clone_to_agb.py) — Local F5-TTS singing & GarageBand staging helpers.

---

## Adding a New Skill

1. Create `skills/<skill-name>/SKILL.md` with `name` and `description` YAML frontmatter.
2. Run `./install.sh` to symlink it into `~/.gemini/config/skills/`.
3. Commit and push to `main`.
