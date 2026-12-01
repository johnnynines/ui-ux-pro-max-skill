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

**On Shockwave (checked 2026-12-01):** all of this runs. The system packages are installed; `cargo test -p gpui-kit-recipes` passes and `cargo test -p gpui-kit --features test-support,component,assets --test rendering` renders for real offscreen (Mesa Vulkan, no display). For your app, write GPUI test-window tests for interaction and focus, and offscreen rendering tests where layout or colour matters (follow GPUI Kit's `crates/kit/tests/rendering.rs` pattern). Not checkable here: native window chrome and screen-reader output; mark those untested. Details: `docs/notes/gpui-on-shockwave.md` in the `ui-ux-pro-max-skill` repo.