# GPUI Kit on Shockwave

## Status (2026-12-01)

GPUI Kit builds, tests and renders on this host.

- Rust 1.100.1 (rustup, user-level in `~/.cargo`).
- System packages installed by Johnny: `clang libfontconfig-dev libwayland-dev libxkbcommon-x11-dev libx11-xcb-dev libssl-dev libasound2-dev libwebkit2gtk-4.1-dev libxdo-dev libayatana-appindicator3-dev librsvg2-dev` (the last four are Tauri's). Already present: `gcc g++ build-essential pkg-config libzstd-dev libvulkan1 mesa-vulkan-drivers`. Not installed: `vulkan-validationlayers` (GPU debugging only).
- GPUI Kit clone at 4dfa9ed:
  - `cargo test -p gpui-kit-recipes`: 6 passed (lib, controlled_value, gpui_test_contract, settings), build 35s.
  - `cargo test -p gpui-kit --features test-support,component,assets --test rendering`: `rendering: 17 passed (real offscreen renderer)` — Mesa's Vulkan driver, no display. Covers focus lines, hover colours, menu/list/table keyboard highlight, light and dark themes.

## What this means for verification

- Interaction tests (GPUI test window) and real offscreen rendering both work headless here.
- Not checkable here: native window chrome and OS-level accessibility (screen readers).
- Tauri's packages are installed too, so `cargo check` in `src-tauri` should work; not yet run, as there is no Tauri project on this host.
