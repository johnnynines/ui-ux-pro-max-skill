# GPUI Kit on Shockwave

## Status

Not checked yet. The Rust toolchain is absent (`cargo` is not installed). Installing rustup (user-level, `~/.cargo`) is pending user approval.

## Host facts

- Debian 13 (trixie), kernel 6.12.118, x86_64
- Headless (no display session)
- `/dev/dri/card0` and `/dev/dri/renderD128` present
- `vulkaninfo` not installed

## Commands to run once approved

From a GPUI Kit clone (commit 4dfa9ed), taken from the acceptance table in `examples/ai_recipes/README.md`:

```
cargo test -p gpui-kit-recipes     # consumer crate compiles against gpui-kit alone, passes interaction tests
script/check-ai rust               # component conventions, no default features
```

Also record: toolchain version, system packages needed (and whether approved), which commands passed, exact failure text otherwise.

## Interim verification for the desktop skill

Until the toolchain is approved: `cargo check`, plus whichever tests run (`cargo test`). Mark UI interaction, focus, layout and accessibility checks as untested rather than passed.
