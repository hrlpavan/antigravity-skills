# Antigravity Skills

A collection of reusable Antigravity slash-command skills for music, video, design, publishing, and creative workflows.

## Get started

```bash
git clone https://github.com/hrlpavan/antigravity-skills.git
cd antigravity-skills
./install.sh
```

The installer links every skill into `~/.gemini/config/skills/`. Once installed, invoke one by its slash command, such as `/make-great-music`. Each skill's `SKILL.md` explains its workflow and any dependencies; optional tools are not required to use every skill.

## Browse the skills

### Core skills — [`skills/`](./skills/)

| Skill | Use it for |
| --- | --- |
| [`/audio-switching-engineering`](./skills/audio-switching-engineering/SKILL.md) | Switching and balancing audio |
| [`/davinci-flow-fx`](./skills/davinci-flow-fx/SKILL.md) | Flow-style DaVinci Resolve effects |
| [`/davinci-resolve-master`](./skills/davinci-resolve-master/SKILL.md) | DaVinci Resolve editing workflows |
| [`/davinci-saas-motion`](./skills/davinci-saas-motion/SKILL.md) | SaaS motion graphics and timelines |
| [`/devto-safari-publish`](./skills/devto-safari-publish/SKILL.md) | Publishing articles to dev.to with Safari |
| [`/flow-edit-resolve`](./skills/flow-edit-resolve/SKILL.md) | Flow edits and Resolve timeline export |
| [`/gta-deep-dive`](./skills/gta-deep-dive/SKILL.md) | Researching and producing GTA explainers |
| [`/gumroad`](./skills/gumroad/SKILL.md) | Gumroad storefront and API workflows |
| [`/hrl-goal-engine`](./skills/hrl-goal-engine/SKILL.md) | Planning and verifying multi-step goals |
| [`/hrl-rapid-4x3`](./skills/hrl-rapid-4x3/SKILL.md) | Fast 4:3 video editing workflows |
| [`/make-great-music`](./skills/make-great-music/SKILL.md) | Orchestrating songwriting and music production |
| [`/viral-gta6-shorts-autopilot`](./skills/viral-gta6-shorts-autopilot/SKILL.md) | Creating GTA 6 short-form video workflows |
| [`/viral-velocity-editor`](./skills/viral-velocity-editor/SKILL.md) | Beat-synced velocity edits |
| [`/voicebox`](./skills/voicebox/SKILL.md) | Local voice design and speech synthesis |
| [`/whop`](./skills/whop/SKILL.md) | Whop payments, subscriptions, and apps |

### Focused collections

| Collection | Skills |
| --- | --- |
| [Apple Design](./apple-design/README.md) | [`/apple-blue-surface`](./apple-design/skills/apple-blue-surface/SKILL.md), [`/apple-liquid-bento-poster`](./apple-design/skills/apple-liquid-bento-poster/SKILL.md), [`/apple-post`](./apple-design/skills/apple-post/SKILL.md) |
| [Apple GarageBand](./apple-garageband/README.md) | [`/dj-production-pipeline`](./apple-garageband/skills/dj-production-pipeline/SKILL.md), [`/garageband-audio-engineering`](./apple-garageband/skills/garageband-audio-engineering/SKILL.md), [`/garageband-backend-engineer`](./apple-garageband/skills/garageband-backend-engineer/SKILL.md) |
| [Anyma Melodic Techno](./anyma-melodic-techno/README.md) | [`/anyma-remix`](./anyma-melodic-techno/skills/anyma-remix/SKILL.md) |
| [Marshmello Future Bass](./marshmello-future-bass/README.md) | [`/marshmello-beat-producer`](./marshmello-future-bass/skills/marshmello-beat-producer/SKILL.md) |
| [MITRAZ Indie Sound](./mitraz-indie-sound/README.md) | [`/mitraz-beat-producer`](./mitraz-indie-sound/skills/mitraz-beat-producer/SKILL.md) |
| [Music, Love & Psychology](./music-love-and-psychology/README.md) | [`/music-emotion-psychology`](./music-love-and-psychology/skills/music-emotion-psychology/SKILL.md), [`/songwriting-master`](./music-love-and-psychology/skills/songwriting-master/SKILL.md) |
| [Vocal Clone Singers](./vocal-clone-singers/README.md) | [`/singer-ariana`](./vocal-clone-singers/female/skills/singer-ariana/SKILL.md), [`/singer-jennie`](./vocal-clone-singers/female/skills/singer-jennie/SKILL.md), [`/singer-lisa`](./vocal-clone-singers/female/skills/singer-lisa/SKILL.md), [`/singer-mitraz`](./vocal-clone-singers/male/skills/singer-mitraz/SKILL.md), [`/vocal-clone-singers`](./vocal-clone-singers/skills/vocal-clone-singers/SKILL.md), [`/vocal-singer-trainer`](./vocal-clone-singers/skills/vocal-singer-trainer/SKILL.md) |

## Repository map

The [repository map](./docs/REPOSITORY_MAP.md) shows how the skill folders, shared scripts, references, and installer connect.

## Shared tools

- [`scripts/`](./scripts/) contains reusable singing and MIDI utilities.
- [`assets/`](./assets/) contains shared media assets.
- Some collections include their own `scripts/`, `references/`, and `templates/` alongside a skill.
- Start with a skill's `SKILL.md` for its exact setup, inputs, and dependencies.

## Add a skill

1. Add `SKILL.md` with `name` and `description` frontmatter under `skills/<name>/`, or inside a collection's `skills/` folder.
2. Run `./install.sh` to link it locally.
3. Add it to this index and the repository map when appropriate.
