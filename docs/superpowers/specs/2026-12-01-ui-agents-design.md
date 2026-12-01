# UI agents: web and desktop — design

Date: 2026-12-01 · Status: for Johnny's approval (builder check done)

## Intent

Johnny wants two Claude Code agents that **design and build** user interfaces:

- **web UI agent** — sites and apps that run in a browser. Replaces the UI work
  of `frontend-web-engineer`, which is then archived.
- **desktop UI agent** — apps that run as desktop apps, built over the next few
  months in Rust and Python. Its job is to get desktop UIs up quickly and make
  them feel like desktop apps, not websites in a window.

This fork (`johnnynines/ui-ux-pro-max-skill`) becomes the home of their shared
design knowledge, reshaped for Johnny's stack instead of the upstream's
everything-for-everyone catalogue.

## Goals

- One agent per surface, each knowing exactly which toolkit to reach for.
- The web agent can run **unattended** as the Shockwave orchestrator's
  `frontend` role, exactly where `frontend-web-engineer` runs today.
- Knowledge lives in skills any session can load, not only inside the agents.
- Library-neutral interaction and accessibility rules (from Vercel's `ui` repo)
  shared by both agents.
- The fork stays small enough for one person to maintain.

## Non-goals

- Adopting `@ui-sdk/*` as a dependency. Its *rules* are extracted; the library
  is not used (it would compete with Nuxt UI).
- Mobile UIs (React Native, Flutter, SwiftUI, Compose) and Windows-only
  toolkits (WPF, WinUI, UWP, Avalonia, Uno, JavaFX).
- A desktop role in the Shockwave orchestrator. The desktop agent is used
  interactively for now.
- Packaging as a Claude Code plugin now (see "Plugin later").
- Tracking upstream (`nextlevelbuilder/ui-ux-pro-max-skill`). After trimming,
  the fork diverges; useful upstream data changes are cherry-picked by hand.

## Anti-goals (failure even if it "works")

- Tauri apps that look and behave like web pages: hover-only affordances,
  marketing-style spacing, no keyboard shortcuts, no native menus.
- Two competing component libraries in one web project.
- Agent prompts so large every run loads everything.
- A web agent that asks questions into an empty room when run by the
  orchestrator, or claims done without loading the page.

## Constraints

- **Web stacks in use:** dreamthengo — Nuxt 4.6, Nuxt UI 4, Tailwind 4;
  nuxt-app — Nuxt 3, shadcn-vue (vendored in `components/ui/`), Tailwind.
  The agent follows whatever the project already uses; the default for a new
  project is Nuxt 4 + Nuxt UI + Tailwind 4.
- **Desktop stacks:** Tauri (Rust backend, Vue/Nuxt webview UI — same web
  stack as above), GPUI Kit (`gpui-kit` crate, native Rust GPU UI), and a
  Python UI toolkit when Python is not behind Tauri. **Python toolkit: PySide6
  (Qt)** — confirmed by Johnny 2026-12-01: mature, native widgets, cross-platform, LGPL, and
  this fork already has `pyside6-qss` stack data.
- **Orchestrator contract:** `shockwave-orchestrator/src/roles.ts:295` runs the
  `frontend` role as agent `frontend-web-engineer`, model sonnet, effort high,
  `permissionMode: auto`, with npm/npx/docker exec/docker run/curl allowed for
  the render gate. **Johnny approved changing the role** (2026-12-01): add
  `Bash(python3 *)` so the `ui-ux-pro-max` search runs unattended (a command
  off the list blocks a herdr run). The board-specific render gate
  (`RENDER_GATE`, `roles.ts:130`) stays in `roles.ts`, per
  `~/.claude/agents/README.md`; the `web-ui` skill carries only the general
  rule (load the page, match own markup, read the log) and defers to the gate
  appended at launch. Playwright MCP is not added to the role for now (Claude's
  call; curl covers the gate). This is a reviewed change in the orchestrator
  repo, on a branch.
- **Host:** Debian, headless server (Shockwave). Web pages can be verified by
  loading them (curl, Playwright MCP). Desktop visual checks are limited: Tauri
  UIs can be checked through their Vite dev server in a browser; GPUI Kit
  through its headless UI integration tests (and optionally its wasm build).
  Native window rendering itself cannot be eyeballed on this host. **First
  build step (Claude's call):** check that a GPUI Kit example and its headless
  tests build and run here (Vulkan/GPU may be missing); if not, the desktop
  skill says so and verification for GPUI falls back to `cargo check` + tests
  that do run.
- **Licences:** Vercel `ui` is Apache-2.0; GPUI Kit is Apache-2.0. Extracted or
  copied material carries an attribution note with the source commit.
- **Sources read:** Vercel `ui` @ `b5468c6` (2026-12-01); GPUI Kit `main`
  (record the commit when copying).

## Approaches considered

1. **Short agents that load skills from the fork — chosen.** Skills hold the
   knowledge; agent files say which skills to load and when. Reusable from any
   session; updating the fork updates the skills.
2. All knowledge in the agent files. Simpler, but every run loads everything
   and nothing is reusable. Rejected.
3. Make the fork a Claude Code plugin shipping agents + skills. One versioned
   repo, but plugin agents get namespaced names (`roles.ts` must change) and
   every change needs a reinstall. **Deferred, not rejected** — the layout
   below keeps it a small step.

Also decided: **extract, don't fork, Vercel `ui`** — we read it once and
rewrite the library-neutral parts; a fork would be an extra repo to sync.
**Tauri belongs to the desktop agent** — it applies desktop conventions to a
web-tech UI.

## Design

### Repo layout (this fork)

```
.claude/skills/              # all skills; plugin.json already points here
  ui-ux-pro-max/             # existing search tool + data, trimmed
  web-ui/                    # new
  desktop-ui/                # new
  ui-behavior/               # new, extracted from Vercel ui
  ui-unslop/                 # new, adapted from Vercel ui-sdk-unslop
  gpui-kit/                  # copied from longbridge/gpui-kit/skills
  gpui-kit-design-guides/    # copied from longbridge/gpui-kit/skills
agents/
  web-ui-engineer.md
  desktop-ui-engineer.md
docs/superpowers/specs/      # this document
NOTICE / ATTRIBUTION.md      # sources, commits, licences
```

Installation: each skill directory is symlinked into `~/.claude/skills/`, each
agent file into `~/.claude/agents/` (that directory is its own git repo; the
symlinks get committed there). Symlinks are fine — the upstream's
no-symlinks rule was for Windows users, and this fork is Linux-only.

**Plugin later:** option 3 then means adding `agents` to
`.claude-plugin/plugin.json`, removing the symlinks, and updating the agent
name in `roles.ts`.

### Trimming the fork

Remove: `slides`, `banner-design`, `brand`, `design`, `ui-styling` and
`design-system` skills (keep any piece the builder finds `web-ui` genuinely
needs, folded in); `cli/` (npm installer and its asset mirror); `gallery/`;
`stack/`; `preview/`; `projects/`; translated READMEs; upstream-only CI
(release, version bump, catalogue refresh, asset-sync check);
`.github/copilot-instructions.md`, `.agents/`, marketplace JSON.

Keep the search tool (`search.py`, `core.py`, `design_system.py`) and data.
Collapse the src → cli → .claude triple copy into a single source under
`.claude/skills/ui-ux-pro-max/`. Delete stack CSVs outside scope (see
non-goals); keep `html-tailwind`, `vue`, `nuxtjs`, `nuxt-ui`, `shadcn`,
`pyside6-qss`. Keep the tests that cover what remains and make them pass.
Rewrite `README.md` and `CLAUDE.md` for the fork's new purpose.

### Skills

- **`ui-behavior`** — library-neutral rules rewritten from Vercel `ui`
  `apps/docs/content/docs/core/behaviors/*` (focus, lists, selection, popups,
  trees, drag and drop, direct manipulation, motion, preferences) and
  `packages/core/skills/ui-sdk/references/testing.md` and `patterns.md`: for
  each pattern, the expected keyboard behaviour, focus movement and return,
  ARIA roles/states, dismissal, RTL, and how to test it. No `@ui-sdk` API.
  Used by both agents: on web/Tauri to check what Nuxt UI (Reka UI) or
  shadcn-vue already provide and to fill gaps; on GPUI Kit alongside its
  AccessKit rules.
- **`ui-unslop`** — adapted from `ui-sdk-unslop`: a final pass removing
  generated-looking code (narrating comments, filler docs, impossible-case
  guards, one-caller helpers, vague names) without changing behaviour. Examples
  rewritten for Vue/TS and Rust.
- **`web-ui`** — stack defaults and rules for the web agent: Nuxt 4 + Nuxt UI
  + Tailwind 4 for new work; follow the project otherwise (shadcn-vue in
  nuxt-app). Carries over from `frontend-web-engineer`: reuse-before-adding,
  UI order of preference, no new dependencies without saying so, vendoring
  shadcn-vue components inside the agent's own worktree (never via the shared
  `nuxt-dev` container), responsive + dark mode, and the render gate (load the
  page, match own markup, read the server log). Points to `ui-ux-pro-max`
  for palettes/fonts/styles and to `ui-behavior` for interaction.
- **`desktop-ui`** — desktop design rules that apply whatever the toolkit
  (density, keyboard-first, menus and shortcuts, window chrome, native dialogs,
  tray, platform conventions — drawn from the GPUI Kit design guides), then a
  section per toolkit:
  - *Tauri*: web stack as in `web-ui`, plus Tauri specifics (commands/IPC,
    menus, window config, capabilities/permissions) and how to verify via the
    Vite dev server.
  - *GPUI Kit*: defer to the `gpui-kit` and `gpui-kit-design-guides` skills;
    verify with headless UI integration tests.
  - *PySide6*: layout, Qt widgets vs QML (default: widgets), QSS theming using
    the `pyside6-qss` data, and verification (`QT_QPA_PLATFORM=offscreen`
    with pytest-qt or screenshots).
  - Choosing a toolkit for a new app: a short decision table.
- **`gpui-kit`, `gpui-kit-design-guides`** — copied close to verbatim from
  GPUI Kit, with the source commit recorded; refreshed by re-copying.
- **`ui-ux-pro-max`** — existing skill, description and body trimmed to the
  kept stacks.

### Agents

Both: design *and* build, load `ponytail:ponytail` as house style, run
`ui-unslop` last, use `frontend-design:frontend-design` for new visual
surfaces, never use the `artifact-*` skills for project UI, user-scoped memory
in `~/.claude/agent-memory/<agent>/`. Model `sonnet` in the frontmatter
(same as today; the orchestrator sets its own per role).

- **`web-ui-engineer`** — triggered for browser UI work. Must work unattended:
  no questions into an empty room; state assumptions in its summary. Loads
  `web-ui`, `ui-behavior`, and `ui-ux-pro-max` when choosing a visual system.
- **`desktop-ui-engineer`** — triggered for Tauri, GPUI Kit or PySide6 UI
  work. Loads `desktop-ui`, `ui-behavior`, and the toolkit's skills.

### Cut-over from `frontend-web-engineer`

1. **Trial:** run `web-ui-engineer` interactively on board card **#56
   "Repository select"** (nuxt-app, currently an empty `pm` card). Scope
   (Claude's call, picked by Johnny's instruction): in `pages/work/index.vue`,
   replace the free-text "Repository (absolute host path)" input with a select
   of known repos, defaulting to nuxt-app, with a way to enter another path.
   Where the list comes from (existing cards' repos, or the orchestrator's
   admitted repos) is for the agent to propose. Fill in the card's description
   and criteria before the run. **Passes when:** the page loads from the
   task's own worktree with the agent's markup and a clean server log; the
   select is keyboard-usable and labelled; `ui-unslop` ran; the agent asked no
   questions; Johnny reviews the result and agrees. It lands through a normal
   PR in nuxt-app.
2. Change `roles.ts` `frontend.agent` to `web-ui-engineer` and add
   `Bash(python3 *)`; restart the
   orchestrator service (needs Johnny's approval, as for any restart).
3. Move `frontend-web-engineer.md` to `~/.claude/agents/archive/` (outside the
   agent search path) and its memory to
   `~/.claude/agent-memory/archive/frontend-web-engineer/`; copy still-true
   entries (the nuxt-app notes) into `web-ui-engineer`'s memory first.
   Update `~/.claude/agents/README.md`.

## Left to the builder

- Exact wording and section structure of each skill; how much of each Vercel
  behaviour doc survives the rewrite.
- Which upstream tests and scripts survive the trim.
- The toolkit decision table's contents.
- Whether to use the `skill-author` agent to draft the new skills.
- Commit granularity and branch names. The repo's CLAUDE.md says branch + PR,
  never push to `main`. **PRs must target the fork, not upstream:** run
  `gh repo set-default johnnynines/ui-ux-pro-max-skill` first, since `gh pr
  create` in a fork defaults to the parent repo.
