#!/usr/bin/env bash
# install.sh: idempotent symlinks; refuses to overwrite anything that is not its own link.
set -euo pipefail
cd "$(dirname "$0")/.."
home=$(mktemp -d)
trap 'rm -rf "$home"' EXIT
fail() { echo "FAIL: $*"; exit 1; }

CLAUDE_HOME=$home ./install.sh || fail "first run exited $?"
before=$(ls -l "$home/skills" "$home/agents")
for d in .claude/skills/*/; do
  n=$(basename "$d")
  [ "$(readlink "$home/skills/$n")" = "$PWD/.claude/skills/$n" ] || fail "skill $n not linked"
done
for f in agents/*.md; do
  [ "$(readlink "$home/agents/$(basename "$f")")" = "$PWD/$f" ] || fail "agent $f not linked"
done

CLAUDE_HOME=$home ./install.sh || fail "second run exited $?"
[ "$(ls -l "$home/skills" "$home/agents")" = "$before" ] || fail "second run changed links"

rm "$home/skills/web-ui"
echo keep > "$home/skills/web-ui"
if out=$(CLAUDE_HOME=$home ./install.sh 2>&1); then fail "run over a regular file exited 0"; fi
grep -q "refusing: $home/skills/web-ui exists" <<<"$out" || fail "no refusal message: $out"
[ "$(cat "$home/skills/web-ui")" = keep ] || fail "regular file was changed"

echo "test_install: ok"
