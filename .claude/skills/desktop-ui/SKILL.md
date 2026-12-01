---
name: desktop-ui
description: Rules for designing and building desktop application UI with Tauri v2 (Rust backend, Vue/Nuxt webview), GPUI Kit (native Rust GPU UI) or PySide6 (Qt widgets), covering desktop conventions that hold in every toolkit (density, keyboard-first, menus and shortcuts, window chrome, native dialogs, tray, macOS/Windows/Linux fit), which toolkit fits a project, and how to verify the result. Use when building, changing or reviewing a desktop app's interface.
---

# Desktop UI

A desktop app is not a web page in a window. The failure this skill exists to prevent: hover-only actions, marketing spacing, no keyboard shortcuts, no menu bar, a full-window scroll, web dialogs where the OS has native ones.

## Pick the toolkit

An existing project keeps its toolkit. For a new one:

| Toolkit | Fits when | Avoid when | Reference |
|---|---|---|---|
| **Tauri v2** | The UI is forms, documents or dashboards the web stack already does well; the team knows Vue/Nuxt; small installers; a Rust backend for file, OS or long-running work. | The app is mostly custom rendering at high frame rates, or it must look and feel exactly native on every OS (the webview differs per platform: WebKitGTK on Linux, WebKit on macOS, WebView2 on Windows). | [tauri.md](references/tauri.md) |
| **GPUI Kit** | Dense, fast, keyboard-heavy tools (editors, data grids, inspectors); all-Rust codebase; you want GPU rendering and no webview. | The team cannot work in Rust, or the app needs web content, or it must be verified on this host today (see the reference). | [gpui-kit.md](references/gpui-kit.md) |
| **PySide6** | Python codebase or Python libraries at the core (data, science, automation); mature native widgets (tables, trees, docks, dialogs) out of the box. | Heavy custom visual identity that fights Qt's widget styling; a tiny-installer requirement. | [pyside6.md](references/pyside6.md) |

Read the reference for the toolkit before writing code. Each ends with a `## Verify` section; do what it says before calling work done.

## Desktop rules (every toolkit)

The source of these rules is the GPUI Kit Design Guides in [`gpui-kit-design-guides`](../gpui-kit-design-guides/SKILL.md). They are written for GPUI but the conventions are toolkit-independent; read the guide for a new screen or a redesign (sections: Design thesis, Start from the task, Layout patterns, Interaction states, Feedback and overlays, Internationalization and platform fit, Accessibility checklist, Design review checklist). The floor:

1. **Density.** Medium density for most chrome and workflows; compact for toolbars, menus, tables and repeated data; large only for onboarding or sparse forms. Change density for a whole region, not one control. No hero sections, no landing-page whitespace, no centred narrow column in a wide window.
2. **Keyboard first.** Every action is reachable and operable by keyboard; focus order follows visual order; focus stays visible and returns to its trigger after an overlay closes. Frequent commands get shortcuts using the platform's standard keys (Save, Open, Undo, Find, Preferences, Quit) rather than invented ones.
3. **Menus and command surfaces.** A menu bar (macOS: the app menu first) holds every command, with its shortcut shown. Keep the primary or frequent action visible as a labelled button; secondary region actions behind a visible dropdown; object-scoped commands in a context menu. A hover-revealed icon is only a shortcut to a command that exists elsewhere; never the only path to a destructive or essential action. The same command uses the same verb, shortcut and enabled state everywhere it appears.
4. **Stable shell.** Pick one: single workspace, sidebar workspace, master-detail, document workspace (tabs or docks), utility window. Navigation stays put while content changes. Only the region that overflows scrolls, never the whole window.
5. **Resizable windows.** Set a minimum window size. As the window narrows: keep the primary task, shrink resizable panes to their minimum, collapse secondary labels and inspectors, move low-frequency actions into a menu. Do not hide an action without another path to it. Remember window size, position and pane splits between launches.
6. **Window chrome.** Keep native decorations unless there is a reason not to. A custom title bar must keep a drag region, the platform's window controls on the platform's side, and double-click-to-maximise; do not put editing commands on title clicks.
7. **Native dialogs and overlays.** Use the OS dialogs for open, save, folder pick and message boxes. Choose the smallest surface: tooltip, popover, menu, notification, dialog, alert dialog, sheet. Escape dismisses the topmost layer. Confirmations name the object and verb: `Delete "Roadmap"?` with a `Delete` button, not `Are you sure?` with `OK`.
8. **Tray and background.** A tray icon only when the app does useful work while its window is closed (sync, monitoring, a global shortcut). Its menu offers Show/Hide and Quit at least. If closing the window keeps the app running, make that visible and give a Quit path.
9. **Platform fit.** Cmd on macOS, Ctrl on Windows and Linux; follow system light/dark appearance; native scrollbars and menu placement; Settings is under the app menu on macOS and under File or Edit (Edit > Preferences is common on Linux) elsewhere. Keep the information architecture the same across platforms; do not erase familiar platform behaviour for pixel equality.
10. **State is visible.** Hover, focus, pressed, selected, disabled, loading, validation and destructive states each look distinct. Cursor: arrow for buttons and controls, pointing hand only for links. Loading treatments only for real waiting.
11. **Tokens, not values.** Colours, radii, spacing and type come from the toolkit's theme (Tailwind/Nuxt UI tokens, `cx.theme()`, a QSS palette), not scattered literals.

## Design and behaviour

- Pick style, palette and type with `ui-ux-pro-max`:
  - `python3 ../ui-ux-pro-max/scripts/search.py "<query>" --design-system` for a whole-product direction.
  - `python3 ../ui-ux-pro-max/scripts/search.py "<query>" --stack pyside6-qss` for PySide6; Tauri uses the web stacks (`nuxt-ui`, `vue`, `nuxtjs`, `shadcn`, `html-tailwind`).
  - These paths are relative to this skill's base directory (Claude Code shows it when the skill loads). From the project, use the quoted absolute path `<base dir>/../ui-ux-pro-max/scripts/search.py`; with `--persist`, pass an absolute `--output-dir`.
  - See [`ui-ux-pro-max`](../ui-ux-pro-max/SKILL.md).
- Interactive widgets (lists, trees, grids, popups, drag and drop): [`ui-behavior`](../ui-behavior/SKILL.md) for keys, focus and tests. Its ARIA parts apply to Tauri; in GPUI and Qt use the toolkit's accessibility roles and names instead.
- When the agent also has `frontend-design:frontend-design`, load it before a new visual surface.
- Run [`ui-unslop`](../ui-unslop/SKILL.md) after your last code edit, before lint/tests and the report.

## Done means

You ran every command in the reference's `## Verify` section that can run on this host and saw it pass, and you checked the keyboard path for what you built. Report what you ran and what you saw. Where the Verify section says a check is blocked on this host (GPUI builds, Tauri's `cargo check` until the system packages are installed), do not count it as passed: say it was not run and why, and mark interaction, focus, layout and accessibility as untested.

## Unattended

Do not ask questions nobody can answer. Proceed on a stated assumption, or stop and report what you need. Never install system packages (they need sudo and Johnny's approval); name the missing package in your report.
