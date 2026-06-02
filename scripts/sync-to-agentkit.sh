#!/usr/bin/env bash
set -euo pipefail

repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
skill_name="ableton-extensions-sdk"
src="$repo_root/skills/$skill_name"
agentkit="${AGENTKIT_REPO:-$HOME/the3asic-agentkit}"
dest="$agentkit/skills/$skill_name"

if [ ! -f "$src/SKILL.md" ]; then
  echo "ERROR: missing source skill at $src" >&2
  exit 1
fi

if [ ! -d "$agentkit/.git" ]; then
  echo "ERROR: agentkit repo not found at $agentkit" >&2
  exit 1
fi

mkdir -p "$dest"
rsync -a --delete \
  --exclude "__pycache__" \
  --exclude "*.pyc" \
  "$src/" "$dest/"

python3 "$dest/scripts/validate-skill.py" "$dest"

if [ -x "$agentkit/scripts/setup-codex-skills.sh" ]; then
  "$agentkit/scripts/setup-codex-skills.sh"
fi

echo "Synced $skill_name into $dest"
