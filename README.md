# ui-kit

Personal fork of [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill), turned into the home of skills for two UI agents (web and desktop). Upstream release tooling, the npm CLI, the gallery and the non-core skills were removed. Credit and licence details: see `ATTRIBUTION.md` (added with the attribution task) and `LICENSE`.

## Layout

```
.claude/skills/ui-ux-pro-max/   single source: SKILL.md, data/, scripts/, references/
.claude/skills/<other>/         further skills, added over time
agents/                         agent definitions (added over time)
.claude-plugin/plugin.json      plugin manifest
scripts/                        repo-level tools (validate-csv.py, evaluate-relevance.py)
tests/                          repo layout tests
docs/                           notes, specs, plans
```

## Install

`install.sh` (added in a later task) installs the skills and agents. Until then, point Claude Code at this repo as a plugin, or copy `.claude/skills/*` into `~/.claude/skills/`.

## Search the design database

```bash
python3 .claude/skills/ui-ux-pro-max/scripts/search.py "fintech dashboard" --design-system
python3 .claude/skills/ui-ux-pro-max/scripts/search.py "glassmorphism" --domain style
```

## Tests

```bash
(cd .claude/skills/ui-ux-pro-max/scripts && pytest -q tests)
pytest -q tests
```
