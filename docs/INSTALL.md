# Install

```bash
./install.sh
```

`install.sh` symlinks this fork into Claude Code:

- each `.claude/skills/<name>/` to `~/.claude/skills/<name>`
- each `agents/<name>.md` to `~/.claude/agents/<name>.md`

Because these are symlinks, edits in the fork take effect at once; there is nothing to re-install. Run it again after adding a skill or an agent.

It never overwrites. A target that is already the right symlink is skipped. A target that is a regular file, a directory or a symlink pointing elsewhere is left alone and reported as `refusing: <path> exists`, and the script exits 1 after linking everything else. Move the old one aside and run it again.

Set `CLAUDE_HOME` to install somewhere other than `~/.claude`:

```bash
CLAUDE_HOME=/tmp/claude-test ./install.sh
```

`~/.claude/agents` is its own git repo: commit the two new agent symlinks there by path.

The links follow whatever branch the fork checkout has; keep it on main. `install.sh` never removes links for skills deleted later; remove those by hand.

To uninstall, delete the symlinks.

Test: `bash tests/test_install.sh`.
