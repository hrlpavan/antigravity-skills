# Repository map

This repository is organized around slash-command skills. A skill's `SKILL.md` is its entry point; references, scripts, and templates are optional supporting material.

```mermaid
flowchart LR
    repo["antigravity-skills"]

    subgraph collections["Skill locations"]
        core["skills/<name>/"]
        focused["Focused collections/<br/>skills/<name>/"]
        nested["vocal-clone-singers/<br/>gender/skills/<name>/"]
    end

    subgraph package["A skill package"]
        entry["SKILL.md<br/>name + description"]
        refs["references/<br/>supporting docs"]
        scripts["scripts/<br/>automation"]
        templates["templates/<br/>starter files"]
        entry -. optional .-> refs
        entry -. optional .-> scripts
        entry -. optional .-> templates
    end

    subgraph shared["Shared repository resources"]
        rootScripts["scripts/"]
        assets["assets/"]
        installer["install.sh"]
        readme["README.md<br/>skill index"]
    end

    subgraph local["Local Antigravity setup"]
        target["~/.gemini/config/skills/"]
        command["/skill-name"]
    end

    repo --> core
    repo --> focused
    repo --> nested
    repo --> rootScripts
    repo --> assets
    repo --> installer
    repo --> readme
    core --> entry
    focused --> entry
    nested --> entry
    installer -->|"finds SKILL.md and links skills"| target
    target --> command
    command -->|"loads instructions"| entry
    entry -. "may use" .-> rootScripts
    entry -. "may use" .-> assets
```

## Where to look

| Path | Contents |
| --- | --- |
| [`skills/`](../skills/) | General-purpose skills |
| Collection folders at the repository root | Focused groups such as Apple Design, GarageBand, and music production |
| [`vocal-clone-singers/`](../vocal-clone-singers/) | Singer skills grouped by gender, plus shared vocal tools |
| [`scripts/`](../scripts/) | Shared utility scripts |
| [`assets/`](../assets/) | Shared assets |
| `references/`, `scripts/`, `templates/` inside a skill | Optional materials used by that skill |
| [`install.sh`](../install.sh) | Links discovered skills into the local Antigravity skills directory |

## How installation works

Run `./install.sh` from the repository root. It discovers `SKILL.md` files in `skills/` and nested collection skill folders, then creates or updates a symlink for each skill in `~/.gemini/config/skills/`. Invoke an installed skill with the matching slash command; its `SKILL.md` describes any additional setup it needs.
