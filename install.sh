#!/usr/bin/env bash
# Symlink this fork's skills and agents into ~/.claude (or $CLAUDE_HOME). Never overwrites.
set -euo pipefail
repo=$(cd "$(dirname "$0")" && pwd)
home=${CLAUDE_HOME:-$HOME/.claude}
status=0

link() {  # link <source> <target>
  if [ -L "$2" ] && [ "$(readlink "$2")" = "$1" ]; then return; fi
  if [ -e "$2" ] || [ -L "$2" ]; then echo "refusing: $2 exists"; status=1; return; fi
  ln -s "$1" "$2"
}

mkdir -p "$home/skills" "$home/agents"
for d in "$repo"/.claude/skills/*/; do
  d=${d%/}
  link "$d" "$home/skills/$(basename "$d")"
done
for f in "$repo"/agents/*.md; do
  link "$f" "$home/agents/$(basename "$f")"
done
exit $status
