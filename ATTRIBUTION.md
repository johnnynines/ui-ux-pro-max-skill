# Attribution

This repo is a fork of [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) (MIT), reshaped into skills for two personal UI agents.

| Source repo | Commit | Licence | What was copied / adapted | Into skill |
| --- | --- | --- | --- | --- |
| nextlevelbuilder/ui-ux-pro-max-skill | fork base | MIT | Fork base: the `ui-ux-pro-max` skill and its data/scripts | `ui-ux-pro-max` |
| longbridge/gpui-kit | 4dfa9ed | Apache-2.0 | `skills/gpui-kit` and `skills/gpui-kit-design-guides`, copied verbatim (one vendoring comment added under each SKILL.md frontmatter) | `gpui-kit`, `gpui-kit-design-guides` |
| vercel/ui (npm package `@ui-sdk/core`) | b5468c6 | Apache-2.0 | Adapted: `apps/docs/content/docs/core/behaviors/*`, `packages/core/skills/ui-sdk/references/{testing,patterns}.md`, `.agents/skills/ui-sdk-unslop/SKILL.md` | `ui-behavior`, `ui-unslop` (Tasks 4-5) |

Also copied: `examples/ai_recipes/src/bootstrap.rs` to `.claude/examples/ai_recipes/src/` (link target of `gpui-kit/references/usage.md`).

Apache-2.0 licence text: see `LICENSE` at the root of each source repo at the commit above. Adapted files state their changes in-file.
