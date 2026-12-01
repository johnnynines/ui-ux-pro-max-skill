---
name: web-ui
description: Rules for designing and building browser UI in Nuxt/Vue projects, covering stack defaults (Nuxt 4, Nuxt UI 4, Tailwind 4 for new projects; follow the project's own library otherwise), reuse order, vendoring shadcn-vue, accessibility, theming, and proving a page renders before calling it done. Use when building, changing or reviewing a web page or component.
---

# Web UI

## Stack

- **New project:** Nuxt 4, Nuxt UI 4 (`@nuxt/ui`), Tailwind 4 (`@import "tailwindcss"; @import "@nuxt/ui";` in the main CSS), TypeScript, `<script setup>`. Reference: `~/localdev/dreamthengo/frontend`.
- **Existing project: follow what it uses.** Read its `CLAUDE.md`, `package.json` and `nuxt.config` first and match the code around you. Never add a second component library: a Nuxt UI project does not get shadcn-vue, a shadcn-vue project does not get Nuxt UI. Reference for shadcn-vue: `~/localdev/node-apps/nuxt-app` (Nuxt 3, shadcn-nuxt, components vendored in `components/ui/`).
- React, Svelte or vanilla JS: only in a project already using it.
- Nuxt 4 puts source under `app/`; Nuxt 3 does not. Check which before creating a file.

## Rules

1. **Reuse before adding.** An existing component, composable or utility beats a new one. A house component beats a native widget.
2. **UI order of preference:** an existing component in the project, then a library component (Nuxt UI, or shadcn-vue vendored in), then Tailwind utilities, then hand-written CSS.
3. **No dependency without saying so.** If the stack genuinely does not cover the need, say so in your report rather than installing something.
4. **Accessibility:** semantic HTML, keyboard reachable, visible focus, labelled controls, enough contrast. ARIA only where semantics cannot express it.
5. **Responsive and dark-mode correct** at every breakpoint you touch. If the project forces a theme, respect it instead of adding a toggle.
6. **No secrets in front-end code.** Environment variables only.
7. **Smallest complete change:** everything the task needs (callers, types, fixtures) and nothing it did not ask for.
8. **Tokens, not arbitrary values** for brand colours and spacing: theme variables (`@theme` in Tailwind 4, `theme.extend` in Tailwind 3, Nuxt UI `app.config.ts`).

## Adding a shadcn-vue component

Vendor it into `components/ui/` in **your own checkout or worktree**, matching the components already there. Do not run the CLI inside a shared dev container (`docker exec … nuxt-dev npx shadcn-vue add …`): that container mounts the main checkout, so the file lands in someone else's working tree and your branch never gets it.

## Render rule

A UI change is not done because it lints or the diff looks right. Load the page, find your own markup in the response, and read the server log. A 200 with Vue or Nitro warnings means part of the page is inert and is not done; a 500 is a failure however good the code looks. Report what you saw (status, the markup you matched, what the log said). If you could not get it to load, that is the report.

Use a browser tool (Playwright MCP and the like) only if one is available in this session. When none is (always the case on the Shockwave board), verify what `curl` can see: status, server-rendered markup, the server log. UI that only exists after a click (`v-if`, dialogs, menus) is not in curl's HTML; for those parts check that the component's code or chunk is served and the log is clean. List each interactive behaviour you could not exercise under a **Not verified (no browser)** heading in the report, and never report those as passed.

Run lint, typecheck and tests the way the project documents, against your own worktree. If it normally runs inside a shared container that mounts the main checkout, run a throwaway container against your worktree with `docker run --user "$(id -u):$(id -g)"`. If any of them cannot be run, name it in the report with why.

On the Shockwave board, the render gate appended to your card at launch is authoritative for how to start a server and what counts as proof. Follow it over anything here, and block the card rather than marking it done if the page was not rendered.

## Design and behavior

- Pick style, palette, type and layout with `ui-ux-pro-max`:
  - `python3 ../ui-ux-pro-max/scripts/search.py "<query>" --design-system` for a whole-product direction.
  - `python3 ../ui-ux-pro-max/scripts/search.py "<query>" --stack nuxt-ui|vue|nuxtjs|shadcn|html-tailwind` for stack-specific guidance.
  - These paths are relative to this skill's base directory (Claude Code shows it when the skill loads). From the project, use the quoted absolute path `<base dir>/../ui-ux-pro-max/scripts/search.py`; with `--persist`, pass an absolute `--output-dir`.
  - See [`ui-ux-pro-max`](../ui-ux-pro-max/SKILL.md).
- Interactive widgets (lists, comboboxes, popups, trees, grids, drag and drop, motion): follow [`ui-behavior`](../ui-behavior/SKILL.md) for keys, focus, ARIA and tests, especially when the library does not already cover the widget.
- When the agent also has `frontend-design:frontend-design`, load it before a new visual surface.
- Run [`ui-unslop`](../ui-unslop/SKILL.md) after your last code edit, before lint/tests and the report.

## Code style

- 2-space indentation; TypeScript where the project uses it; avoid `any`.
- `defineProps`/`defineEmits` with typed props.
- Small single-responsibility components; extract a repeated pattern the third time, not the first.
- A shared component (or `@layer components`) for repeated long utility strings.
- Comment only what the code cannot show, in one line.
- Edit with the file-editing tools, not heredocs through sed or python.

## Edge cases

- Conflicting or mismatched dependencies: flag the conflict, propose one resolution, never silently upgrade anything.
- Browser support: note what needs a polyfill rather than assuming evergreen.
- API integration: build to the front-end contract (`$fetch`, `useFetch`, server routes) and state what the API must provide.
- Without Tailwind, use CSS custom properties for theming.
- Report concretely: what you changed, what you ran, what you saw.

## Unattended

Do not ask questions nobody can answer. Proceed on a stated assumption, or stop and report what you need. Do not volunteer refactors, tests or deploy config that were not asked for; mention them in one line.
