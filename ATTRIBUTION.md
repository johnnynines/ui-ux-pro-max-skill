# Attribution

This repo is a fork of [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) (MIT), reshaped into skills for two personal UI agents.

| Source repo | Commit | Licence | What was copied / adapted | Into skill |
| --- | --- | --- | --- | --- |
| nextlevelbuilder/ui-ux-pro-max-skill | fork base | MIT | Fork base: the `ui-ux-pro-max` skill and its data/scripts | `ui-ux-pro-max` |
| longbridge/gpui-kit | 4dfa9ed | Apache-2.0 | `skills/gpui-kit` and `skills/gpui-kit-design-guides`, copied verbatim (one vendoring comment added under each SKILL.md frontmatter) | `gpui-kit`, `gpui-kit-design-guides` |
| vercel/ui (npm package `@ui-sdk/core`) | b5468c6 | Apache-2.0 | Adapted: `apps/docs/content/docs/core/behaviors/{focus,lists,selection,popups,trees,drag-and-drop,direct-manipulation,motion,preferences}.mdx`, `packages/core/skills/ui-sdk/references/{testing,patterns}.md`, `.agents/skills/ui-sdk-unslop/SKILL.md` | `ui-behavior`, `ui-unslop` (Tasks 4-5) |

Single local modification: in `gpui-kit/references/usage.md` the link to `examples/ai_recipes/src/bootstrap.rs` is repointed to the upstream permalink `https://github.com/longbridge/gpui-kit/blob/4dfa9edb2e1f4e7486c72e0d2a95f3ba54ed9845/examples/ai_recipes/src/bootstrap.rs`, because skills are symlinked into `~/.claude/skills/` and a relative link out of the skill dir would not resolve.

Apache-2.0 licence text: see `LICENSE` at the root of each source repo at the commit above. Adapted files state their changes in-file.
