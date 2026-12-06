# Antigravity Skills

Personal collection of reusable [Antigravity](https://antigravity.google/) skills that can be invoked with `/<skill-name>` in any workspace.

## Skills

| Skill | Command | Description |
| :--- | :--- | :--- |
| `davinci-flow-fx` | `/davinci-flow-fx` | DaVinci Resolve 20 Flow-style timeline setup, Optical Flow speed ramps, 5 transitions, and 4 Fusion effects (from `sauc3_75`'s tutorial). |
| `hrl-rapid-4x3` | `/hrl-rapid-4x3` | "12-hour edit" style multi-layer 4:3 (`1440x1080`, `60fps`) velocity & VFX edits with rapid cuts, procedural/B-roll layers (`V1–V5`), vibe-matched SFX & 4-point look-ahead ducking (`A1–A4`), and DaVinci Resolve FCP7 XML export. |
| `make-great-music` | `/make-great-music` | Master orchestrator combining `/music-emotion-psychology` + `/mitraz-beat-producer` + `/garageband-backend-engineer` + `/garageband-audio-engineering` (plus optional `/davinci-flow-fx` or `/hrl-rapid-4x3` video handoff). |

## Sub-Niches

### Apple GarageBand ([`apple-garageband/`](./apple-garageband/README.md))
Audio engineering, mixing, and mastering skills for Apple GarageBand:
- `garageband-audio-engineering` (`/garageband-audio-engineering`) — Session setup, gain staging, EQ, compression, sends, automation, and bounce/export workflow.
- `garageband-backend-engineer` (`/garageband-backend-engineer`) — Automate GarageBand timelines and backend audio pipelines via Python, SMF1 multitrack MIDI, XML Plists, and Core Audio assets.

### Music, Love & Psychology ([`music-love-and-psychology/`](./music-love-and-psychology/README.md))
Emotional songwriting, neuroscience of love/attachment, and psychological arrangement blueprints (designed to pair with `apple-garageband`):
- `music-emotion-psychology` (`/music-emotion-psychology`) — Translate emotion, love, desire, breath physiology, and narrative contrast into BPM, harmony, motifs, and GarageBand-ready MIDI/mix blueprints.

### MITRAZ Indie Sound ([`mitraz-indie-sound/`](./mitraz-indie-sound/README.md))
Indian Indie-Pop / Afro-R&B / Lo-Fi Soul production modeled on MITRAZ (*Nadiyon Sa*, *Akhiyaan*, *Gulaab*):
- `mitraz-beat-producer` (`/mitraz-beat-producer`) — Generate MITRAZ-style 92–100 BPM Afro-R&B grooves, 7th/9th Rhodes chords, synth-brass hooks, deep sub-bass, and GarageBand-ready Type 1 SMF1 MIDI.

### Vocal Clone Singers ([`vocal-clone-singers/`](./vocal-clone-singers/README.md))
Male & Female human singer voice clone skills powered by local `voice-clone-agent` (`F5-TTS`):
- `vocal-singer-trainer` (`/vocal-singer-trainer`) — Train/register any new male or female singer from a 5–15s acapella `.wav` + transcript.
- **Female** ([`female/`](./vocal-clone-singers/female/README.md)): `singer-lisa` (`/singer-lisa`)
- **Male** ([`male/`](./vocal-clone-singers/male/README.md)): `singer-mitraz` (`/singer-mitraz`)

## Install Locally

Symlink all skills in `skills/` into `~/.gemini/config/skills/` so they are available globally:

```bash
./install.sh
```

## Adding a New Skill

1. Create `skills/<skill-name>/SKILL.md` with `name` and `description` YAML frontmatter.
2. Run `./install.sh` to symlink it into `~/.gemini/config/skills/`.
3. Commit and push to GitHub.
