# CLAUDE.md

Guidance for Claude Code (claude.ai/code) in this repository.

## What this is

A personal fork of ui-ux-pro-max-skill that hosts skills and agents for a web UI agent and a desktop UI agent. Plugin name: `ui-kit`. Upstream's npm CLI, gallery, release workflows and extra skills are gone.

## Layout

- `.claude/skills/ui-ux-pro-max/` is the single source (SKILL.md, `data/`, `scripts/`, `references/`). No mirrors, no sync step: edit it in place.
- `.claude/skills/<name>/` other skills; `agents/` agent definitions.
- `scripts/` repo-level tools: `validate-csv.py`, `evaluate-relevance.py`, `relevance_metrics.py`.
- `tests/test_layout.py` pins the expected skills and agents (`EXPECTED_SKILLS`, `EXPECTED_AGENTS`); update it when adding either.
- `install.sh` symlinks the skills and agents into `~/.claude` (see `docs/INSTALL.md`); `tests/test_install.sh` tests it.
- Attribution to upstream: `ATTRIBUTION.md`.

## Search

```bash
python3 .claude/skills/ui-ux-pro-max/scripts/search.py "<query>" --domain <domain> [-n <max_results>]
python3 .claude/skills/ui-ux-pro-max/scripts/search.py "<query>" --design-system
python3 .claude/skills/ui-ux-pro-max/scripts/search.py "<query>" --stack <stack>
```

Run `search.py --help` for domains, stacks and the `--variance/--motion/--density`, `--rtl` and `--tokens` options.

## Tests

Python 3, stdlib only for the skill itself; pytest for tests.

```bash
(cd .claude/skills/ui-ux-pro-max/scripts && pytest -q tests)
pytest -q tests
bash tests/test_install.sh
python3 scripts/validate-csv.py
python3 scripts/evaluate-relevance.py
```

`evaluate-relevance.py` checks fingerprints of the runtime scripts and data against `.claude/skills/ui-ux-pro-max/scripts/tests/fixtures/relevance-thresholds.json`; changing `core.py`, `design_system.py`, `reasoning_contract.py` or any CSV means re-baselining there.

## Git Workflow

Never push directly to `main`. Always:

1. Create a new branch: `git checkout -b feat/...` or `fix/...`
2. Commit changes
3. Push branch: `git push -u origin <branch>`
4. `gh repo set-default johnnynines/ui-ux-pro-max-skill`, then `gh pr create`
