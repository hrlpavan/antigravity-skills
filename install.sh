#!/usr/bin/env bash
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TARGET_DIR="$HOME/.gemini/config/skills"
mkdir -p "$TARGET_DIR"

shopt -s nullglob
for skill_dir in "$REPO_DIR"/skills/*/ "$REPO_DIR"/*/skills/*/ "$REPO_DIR"/*/*/skills/*/; do
  [ -f "${skill_dir}SKILL.md" ] || continue
  name="$(basename "$skill_dir")"
  ln -sfn "${skill_dir%/}" "$TARGET_DIR/$name"
  echo "Linked $name -> $TARGET_DIR/$name"
done
