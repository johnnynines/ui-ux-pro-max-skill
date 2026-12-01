---
name: ui-behavior
description: Library-neutral interaction and accessibility rules (keys, RTL, focus, ARIA roles and states, dismissal, tests) for focus groups, lists and comboboxes, selection, popups, trees, grids, drag and drop, direct manipulation, motion and user preferences. Use when building, reviewing or testing interactive UI in Nuxt UI / Reka UI, shadcn-vue, GPUI Kit or PySide6, especially a widget the component library does not already cover.
---
<!-- Adapted from vercel/ui@b5468c6 (Apache-2.0): apps/docs/content/docs/core/behaviors/*.mdx and packages/core/skills/ui-sdk/references/{patterns,testing}.md. Rewritten as library-neutral rules; that library's API removed; toolkit sections added and checked against official docs on 2026-12-01. See ATTRIBUTION.md. -->

# UI behavior

How an interactive widget must behave: which keys do what, where focus goes and comes back, what assistive technology is told, how it is dismissed, and how to prove it with a test.

## The rule: check what the library already gives you, fill only the gap

1. Open the pattern file below and read its toolkit section for your stack.
2. If a component already provides the behaviour, use it. Test your wiring (names, values, callbacks, where focus lands), not the component's own keys.
3. If it does not, implement the pattern's Keyboard, Focus and ARIA rules for the missing part only, and test every key of that part.
4. Never rebuild a menu, select, dialog, listbox or tree from plain `div`s or buttons to match a screenshot: you lose focus handling, keyboard support and the accessibility contract.

Stacks: **Nuxt UI 4** is built on **Reka UI**, so a Nuxt UI component has the keyboard contract of the Reka part it wraps, and Reka UI is already installed for anything Nuxt UI lacks. **shadcn-vue** copies Reka-based components into your repo. Tauri apps use the same web stack. **GPUI Kit**: see the vendored `gpui-kit` and `gpui-kit-design-guides` skills. **PySide6** (Qt widgets): ARIA maps to `QAccessible` roles and states plus `accessibleName` / `accessibleDescription`.

Older shadcn-vue projects (e.g. nuxt-app) use `radix-vue`, Reka UI's predecessor with the same part names: import from whichever the project has installed (check `package.json`), never add the other.

## Pattern index

| File | Load when |
| --- | --- |
| [focus.md](references/focus.md) | A group with one Tab stop (toolbar, radio group, stepper), typeahead, focus after items are added, moved or removed, mobile input hints |
| [lists.md](references/lists.md) | Listbox, combobox or search over options, long or virtualized lists, chat/log that follows new lines, scroll-wheel pickers, rename in place |
| [selection.md](references/selection.md) | Choosing one or many items, Shift/Ctrl ranges, select all, lasso, cell ranges with copy and paste |
| [popups.md](references/popups.md) | Dialog, alert dialog, popover, menu, tooltip, hover card, sheet/drawer; placement, layering, dismissal |
| [trees.md](references/trees.md) | Hierarchies: file trees, outlines, checkbox trees |
| [grids.md](references/grids.md) | Two-dimensional sets: emoji or swatch pickers, calendars, data grids, spreadsheets |
| [drag-and-drop.md](references/drag-and-drop.md) | Reordering lists, trees, boards; moving items between lists |
| [direct-manipulation.md](references/direct-manipulation.md) | Moving and resizing objects, splitters, swipe actions, press-and-hold, repeat buttons, 2-D pickers, timeline ranges, previews |
| [motion.md](references/motion.md) | Panels that open and close, enter/exit animations, gestures, reduced motion |
| [preferences.md](references/preferences.md) | Theme/colour scheme, density and other saved user choices |
| [testing.md](references/testing.md) | Writing or reviewing tests for any of the above |
