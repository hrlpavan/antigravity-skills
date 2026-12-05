# Antigravity Skills

Personal collection of reusable [Antigravity](https://antigravity.google/) skills that can be invoked with `/<skill-name>` in any workspace.

## Skills

| Skill | Command | Description |
| :--- | :--- | :--- |
| `davinci-flow-fx` | `/davinci-flow-fx` | DaVinci Resolve 20 Flow-style timeline setup, Optical Flow speed ramps, 5 transitions, and 4 Fusion effects (from `sauc3_75`'s tutorial). |

## Install Locally

Symlink all skills in `skills/` into `~/.gemini/config/skills/` so they are available globally:

```bash
./install.sh
```

## Adding a New Skill

1. Create `skills/<skill-name>/SKILL.md` with `name` and `description` YAML frontmatter.
2. Run `./install.sh` to symlink it into `~/.gemini/config/skills/`.
3. Commit and push to GitHub.
