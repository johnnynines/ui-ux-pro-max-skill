# GPUI Kit on Shockwave

## Status

Toolchain installed; build blocked on system packages, pending Johnny (they need sudo). GPUI UI verification is not available on this host until they are installed.

- Rust 1.100.1 (rustup, user-level in `~/.cargo`, approved by Johnny).
- `cargo test -p gpui-kit-recipes` in a GPUI Kit clone at 4dfa9ed fails while building, before any test runs (re-run 2026-12-01):

```
error: failed to run custom build command for `yeslogic-fontconfig-sys v6.0.1`
...
  Package fontconfig was not found in the pkg-config search path.
  ...
The system library `fontconfig` required by crate `yeslogic-fontconfig-sys` was not found.
The file `fontconfig.pc` needs to be installed and the PKG_CONFIG_PATH environment variable must contain its parent directory.
```

- `cargo check` is blocked the same way: the `-sys` crates' build scripts run during check too.

## System packages needed

From GPUI Kit's `script/install-linux.sh` (Debian/apt):

```
gcc g++ clang libfontconfig-dev libwayland-dev libwebkit2gtk-4.1-dev libxkbcommon-x11-dev libx11-xcb-dev libssl-dev libzstd-dev libasound2-dev vulkan-validationlayers libvulkan1
```

Not installed; installing them is Johnny's call. `libwebkit2gtk-4.1-dev` is also Tauri v2's main Linux requirement (Tauri's Debian list adds `build-essential curl wget file libxdo-dev libssl-dev libayatana-appindicator3-dev librsvg2-dev`).

`mesa-vulkan-drivers` is installed. GPUI Kit's CI uses it as the offscreen renderer for its `--test rendering` UI tests on Linux.

## Host facts

- Debian 13 (trixie), kernel 6.12.118, x86_64
- Headless (no display session)
- `/dev/dri/card0` and `/dev/dri/renderD128` present
- `vulkaninfo` not installed

## Commands to run once the packages are installed

From a GPUI Kit clone (commit 4dfa9ed), taken from the acceptance table in `examples/ai_recipes/README.md`:

```
cargo test -p gpui-kit-recipes     # consumer crate compiles against gpui-kit alone, passes interaction tests
script/check-ai rust               # component conventions, no default features
```

In an app: `cargo test`. Record which commands passed, or the exact failure text.

## Until then

GPUI work cannot be compiled or tested here. Report that plainly and mark UI interaction, focus, layout and accessibility checks as untested rather than passed.
