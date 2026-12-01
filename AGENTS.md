# AGENTS.md

Fork of ui-ux-pro-max-skill (plugin `ui-kit`) holding skills for web and desktop UI agents. See `CLAUDE.md` for layout, search commands, tests and Git workflow; it applies to any coding agent.

- Single skill source: `.claude/skills/ui-ux-pro-max/` (edit in place; no mirrors).
- Agents live in `agents/`; install via `./install.sh` (see `docs/INSTALL.md`).
- Tests: `(cd .claude/skills/ui-ux-pro-max/scripts && pytest -q tests) && pytest -q tests`
- Upstream credit: `ATTRIBUTION.md`.
