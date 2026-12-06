# Apple GarageBand — Audio Engineering

Sub-niche of `antigravity-skills` focused on **Apple GarageBand** audio engineering, mixing, vocal/dialogue chains, sound design, and mastering workflows.

## Skills

| Skill | Command | Description |
| :--- | :--- | :--- |
| `garageband-audio-engineering` | `/garageband-audio-engineering` | Core GarageBand macOS audio engineering workflow: session setup, gain staging, EQ, compression, time-based FX, automation, bounce/export specs, and backend/file architecture reference. |
| `garageband-backend-engineer` | `/garageband-backend-engineer` | Architect and automate Apple GarageBand timelines and backend audio pipelines using Python, Type 1 Standard MIDI (SMF1), XML Plists, AppleScript injection, and Core Audio asset orchestration. |

## References

- [Apple GarageBand for Mac — Official User Guide Reference](./skills/garageband-audio-engineering/references/apple-garageband-mac-user-guide.md) — 17 core engineering chapters from Apple Support (Groove Track, Flex Time, Smart Controls, Audio Units, EQ, Master Track, Automation, Export, Audio/MIDI & Advanced settings, Shortcuts).
- [GarageBand Backend Architecture](./skills/garageband-audio-engineering/references/garageband-backend-architecture.md) — `.band` bundle internals, `.plist` / `ProjectData` serialization, `.wav`/`.aif`/`.caf`/`.mid` containers, and Audio Unit (`.component`) architecture.

## Adding More GarageBand Skills

1. Create `apple-garageband/skills/<skill-name>/SKILL.md`.
2. Run `../install.sh` from the repo root to symlink it into `~/.gemini/config/skills/`.
3. Commit and push to GitHub.
