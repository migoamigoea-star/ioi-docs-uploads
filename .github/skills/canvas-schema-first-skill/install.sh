#!/usr/bin/env sh
set -eu

SKILL_NAME="canvas-schema-first-skill"
SCRIPT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)

copy_skill() {
  target_root="$1"
  mkdir -p "$target_root"
  rm -rf "$target_root/$SKILL_NAME"
  cp -R "$SCRIPT_DIR" "$target_root/$SKILL_NAME"
  printf 'Installed %s to %s\n' "$SKILL_NAME" "$target_root/$SKILL_NAME"
}

if [ -d "$HOME/.agents" ]; then
  copy_skill "$HOME/.agents/skills"
  exit 0
fi

if [ -d "$HOME/.claude" ]; then
  copy_skill "$HOME/.claude/skills"
  exit 0
fi

printf 'No supported global skill root detected. The project-local copy is already available at %s\n' "$SCRIPT_DIR"
