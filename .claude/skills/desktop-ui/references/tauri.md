# Tauri v2

The webview UI is a web app: follow [`web-ui`](../../web-ui/SKILL.md) for stack, reuse order, components, theming and code style. This page covers what changes because it runs in a desktop window, and the Tauri v2 APIs that carry it. API facts here were checked against v2.tauri.app on 2026-12-01; for anything not shown, check the Tauri docs rather than guessing, and do not use Tauri v1 examples (v1 put window config under `tauri.windows` and had an `allowlist`; v2 uses `app.windows` and capabilities).

## Make it a desktop app, not a page

- Apply the desktop rules in [the skill](../SKILL.md): compact density, a native menu bar with shortcuts, no hover-only actions, only the overflowing region scrolls (set `overflow: hidden` on the root and scroll the pane).
- Use native dialogs (`@tauri-apps/plugin-dialog`), not `window.alert`/`confirm` or a web modal, for open, save and message boxes.
- No marketing layout: no hero, no centred max-width column, no footer. The window is the app shell.
- Buttons get `cursor: default`, not the pointing hand. Tailwind v4's preflight already does this; v3's preflight sets `cursor: pointer` on buttons, so check the project's Tailwind version and add `cursor-default` (or a base rule) on v3.
- Text that is UI chrome (labels, toolbar, menus) should not be selectable; content should be.

## Nuxt setup

From the Tauri Nuxt guide (`/start/frontend/nuxt/`):

- `nuxt.config.ts`: `ssr: false` (Tauri serves static files, no server), `devServer.host: '0'`, `vite.clearScreen: false`, `vite.envPrefix: ['VITE_', 'TAURI_']`, `vite.server.strictPort: true`, and ignore `src-tauri` in watching (`ignore: ['**/src-tauri/**']`) to avoid EMFILE.
- `src-tauri/tauri.conf.json` `build`: `beforeDevCommand` runs the Nuxt dev server (`npm run dev`), `beforeBuildCommand` runs `npm run generate`, `devUrl: "http://localhost:3000"`, `frontendDist: "../dist"`.
- Server routes, `useFetch` to `/api/*` and anything Nitro do not exist at runtime. Backend work is a Rust command.

## Commands (IPC)

```rust
// src-tauri/src/lib.rs
#[tauri::command]
async fn open_project(path: String) -> Result<Project, Error> { /* ... */ }

pub fn run() {
    tauri::Builder::default()
        .plugin(tauri_plugin_dialog::init())
        .invoke_handler(tauri::generate_handler![open_project, save_project])
        .run(tauri::generate_context!())
        .expect("error while running tauri application");
}
```

```ts
import { invoke } from '@tauri-apps/api/core'
const project = await invoke<Project>('open_project', { path })
```

- Register every command in one `generate_handler!`; a second `invoke_handler` call replaces the first.
- Rust snake_case arguments are camelCase in the JS object (`invoke_message` is `invokeMessage`).
- Return `Result`; a custom error type must implement `serde::Serialize`. The JS promise rejects with the error, so show it in the UI near the action.
- Async commands cannot borrow arguments (`&str`) unless they return a `Result`; take owned types.
- Rust to UI: events (`use tauri::Emitter; app.emit("name", &payload)`, listen with `listen` from `@tauri-apps/api/event`) for notifications; `tauri::ipc::Channel<T>` as a command argument (JS: `new Channel<T>()` from `@tauri-apps/api/core`, `onmessage`) for ordered streams such as progress.
- Wrap `invoke` calls in a composable per domain; components do not call `invoke` directly.

## Menus and shortcuts

Build the app menu in Rust in `.setup` (or from JS with `Menu` from `@tauri-apps/api/menu` and `menu.setAsAppMenu()`):

```rust
use tauri::menu::{MenuBuilder, MenuItem, SubmenuBuilder};
use tauri::Emitter; // for app.emit

let save = MenuItem::with_id(app, "save", "Save", true, Some("CmdOrCtrl+S"))?;
let file = SubmenuBuilder::new(app, "File").item(&save).separator().quit().build()?;
let edit = SubmenuBuilder::new(app, "Edit").undo().redo().separator().cut().copy().paste().build()?;
let menu = MenuBuilder::new(app).items(&[&file, &edit]).build()?;
app.set_menu(menu)?;
app.on_menu_event(|app, event| match event.id().0.as_str() {
    "save" => { let _ = app.emit("menu:save", ()); }
    _ => {}
});
```

- The accelerator is the last argument of `MenuItem::with_id` (`Option<&str>`). Use `CmdOrCtrl` (also accepted: `CommandOrControl`, `CommandOrCtrl`, `CmdOrControl`) for the modifier that is Cmd on macOS and Ctrl elsewhere; plain `Ctrl` stays Ctrl on macOS too. Source: the accelerator parser in Tauri's menu crate `muda` (`src/accelerator/mod.rs`); the Tauri menu guide itself only shows `"Ctrl+Z"`.
- Predefined items (`copy`, `paste`, `undo`, `quit`, ...) come from `SubmenuBuilder` methods or `PredefinedMenuItem`; use them so the OS handles text editing.
- On macOS, top-level entries must be submenus and the first submenu is the application menu.
- In-window shortcuts that are not menu items: a keydown handler in the webview. `@tauri-apps/plugin-global-shortcut` registers system-wide shortcuts; use it only for a deliberate global hotkey.

## Windows

`src-tauri/tauri.conf.json`, `app.windows[]` (v2 field names; defaults in brackets):

```json
{ "label": "main", "title": "Notes", "width": 1100, "height": 720,
  "minWidth": 640, "minHeight": 420, "resizable": true, "decorations": true }
```

- `label` ["main"] is what capabilities match on, not `title`.
- Always set `minWidth`/`minHeight`; the default window is 800×600 with no minimum stated.
- Keep `decorations: true`. For a custom title bar, set it `false`, put `data-tauri-drag-region` on the drag element (it applies only to the element that carries it), add your own close/minimise/maximise buttons, and grant `core:window:allow-close`, `core:window:allow-minimize`, `core:window:allow-toggle-maximize`, `core:window:allow-start-dragging`. On macOS a transparent title bar (`titleBarStyle`, `hiddenTitle`) keeps native traffic lights.
- `theme` unset follows the system theme; follow it in CSS with `prefers-color-scheme`.

## Capabilities and permissions

- Files in `src-tauri/capabilities/*.json` (or TOML), all enabled unless `tauri.conf.json` lists specific ones.
- Fields: `identifier`, `description`, `windows` (labels), `permissions`, optional `platforms`, `remote`.

```json
{
  "$schema": "../gen/schemas/desktop-schema.json",
  "identifier": "main-capability",
  "windows": ["main"],
  "permissions": ["core:default", "dialog:default"]
}
```

- `core:default` bundles the default sets of the core modules (app, event, image, menu, path, resources, tray, webview, window). Finer grants are per module (`core:window:allow-set-title`). Plugins use `<plugin>:default` and `<plugin>:allow-<command>` (`fs:default`, `global-shortcut:allow-register`); the dialog plugin's default set allows open, save and message. The generated `src-tauri/gen/schemas/` files list every valid identifier.
- Your own app commands are allowed for all windows by default; restrict them with `tauri_build::AppManifest::new().commands(...)` in `build.rs` if needed.
- Grant the narrowest permission the feature needs. A plugin call that fails with a permission error means a missing capability entry, not a code bug.

## Dialogs and tray

- Dialog plugin: `npm run tauri add dialog`, or by hand `cargo add tauri-plugin-dialog` in `src-tauri`, `.plugin(tauri_plugin_dialog::init())` on the builder, and `npm install @tauri-apps/plugin-dialog`. JS: `open`, `save`, `ask`, `confirm`, `message`, e.g. `await message('File not found', { title: 'Notes', kind: 'error' })`.
- Tray: enable the `tray-icon` feature on `tauri` in `Cargo.toml`; `tauri::tray::TrayIconBuilder::new().menu(&menu).on_menu_event(...).build(app)?`. The menu opens on left click too unless `show_menu_on_left_click(false)`. JS: `TrayIcon` from `@tauri-apps/api/tray`.

## Verify

On this headless host there is no window to open. Prove the UI renders in the dev server, then that the Rust side compiles:

```bash
npm run dev -- --port 3000 & DEV_PID=$!   # the Nuxt/Vite dev server Tauri would load
curl -s http://localhost:3000/ | grep -c __nuxt   # then load it in a browser tool
kill $DEV_PID                              # stop it when done; check nothing still holds the port (ss -ltnp | grep 3000)
```

- `ssr: false` means curl sees only the shell; load the page in a browser tool if one is available (otherwise list it under Not verified (no browser)) to see your markup, use the keyboard path, and read the console. `invoke` has no backend outside Tauri, so mock the composables that wrap it for this check (or guard them; check the Tauri docs for the current way to detect the Tauri runtime) and say which.
- Follow the render rule in [`web-ui`](../../web-ui/SKILL.md): status, markup you matched, what the console and server log said.

```bash
cd src-tauri && cargo check
```

`cargo check` needs Tauri's Linux system packages (`libwebkit2gtk-4.1-dev`, `build-essential`, `libxdo-dev`, `libssl-dev`, `libayatana-appindicator3-dev`, `librsvg2-dev`). As of 2026-12-01 they are not installed on Shockwave and installing them needs Johnny; if `cargo check` fails on a missing `pkg-config` library, report that rather than claiming the Rust side compiles. Native menus, dialogs, tray and window chrome cannot be checked headless: mark them untested.
