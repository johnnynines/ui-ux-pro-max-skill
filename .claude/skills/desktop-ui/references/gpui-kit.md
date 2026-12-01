# GPUI Kit

GPUI Kit has its own vendored skills, and they are normative. Do not work from this page:

- [`gpui-kit`](../../gpui-kit/SKILL.md): crate layout, component conventions, the tested application recipe, GPUI mechanics (actions and keybindings, focus, entities, async, tests) and the Coding Guides.
- [`gpui-kit-design-guides`](../../gpui-kit-design-guides/SKILL.md): the Design Guides. Read them before any visible change and finish with their Design review checklist.

What this skill adds on top: the cross-toolkit desktop rules in [the skill](../SKILL.md) (they are drawn from the same Design Guides), and the honest verification state of this host below.

## Before writing code

State the primary task, the state owner, the component composition and the keyboard path (the Design Guides ask for this). Every command with a natural key gets an Action and a key binding, and appears in a menu. Use `DropdownMenu`/`ContextMenu` instead of hover toolbars, and `cx.theme()` tokens instead of literal colours. Do not infer a GPUI API from React or shadcn examples; look it up in the `gpui-kit` references.

## Verify

Once GPUI Kit's Linux system packages are installed on the host, run from the app (or from a GPUI Kit clone at 4dfa9ed for the recipe gate):

```bash
cargo test                          # the app's own tests, including GPUI test-window interaction tests
cargo test -p gpui-kit-recipes      # GPUI Kit clone: consumer crate compiles against gpui-kit alone and passes interaction tests
script/check-ai rust                # GPUI Kit clone: component conventions, no default features
```

GPUI's test window checks interactions, not visual layout or OS accessibility; GPUI Kit's own CI renders offscreen with `--test rendering` on Mesa's Vulkan driver.

**State on Shockwave as of 2026-12-01: GPUI UI verification is not available.** Rust 1.100.1 is installed, but the build stops at `yeslogic-fontconfig-sys` because `fontconfig` is missing from pkg-config, and the packages that fix it (listed in `docs/notes/gpui-on-shockwave.md` in the `ui-ux-pro-max-skill` repo: `gcc g++ clang libfontconfig-dev libwayland-dev libwebkit2gtk-4.1-dev libxkbcommon-x11-dev libx11-xcb-dev libssl-dev libzstd-dev libasound2-dev vulkan-validationlayers libvulkan1`) need sudo and are pending Johnny. `cargo check` is blocked by the same `-sys` crates, so even compilation cannot be shown. Until the packages are in: say so in the report, do not claim the code compiles, and mark interaction, focus, layout and accessibility as untested rather than passed. Never install the packages yourself.
