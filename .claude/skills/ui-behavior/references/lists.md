# Lists

<!-- Adapted from vercel/ui@b5468c6 apps/docs/content/docs/core/behaviors/lists.mdx and packages/core/skills/ui-sdk/references/patterns.md (Apache-2.0): rewritten as library-neutral rules, toolkit sections added. -->

Options you move through and search (listbox, combobox), long lists, logs that follow their end, scroll-wheel pickers, and renaming in place.

## Keyboard

**Listbox** (real focus on options) and **combobox** (focus stays in a text input, a highlight moves over the options):

| Key | Does |
| --- | --- |
| Up / Down | Move the highlight; past either end wraps unless the design says otherwise |
| PageUp / PageDown | Move the highlight a page |
| Home / End, typed letters | Listbox: first / last option, typeahead. Combobox: they edit the input text |
| Enter | Choose the highlighted option |
| Escape | Combobox: close the list (and restore the chosen value's text) |

- Typing in a combobox filters: case- and accent-insensitive "contains" by default. When the query changes, highlight the first match. Show a message when nothing matches.

**Scroll-wheel picker** (time drums): Up/Down step one option, Home/End to the ends, PageUp/PageDown a screenful; a horizontal strip uses Left/Right and runs from the right in RTL. The option at the centre is the value; after scrolling stops, it settles on the nearest enabled option.

**Rename in place:** Enter, F2 or double-click starts editing; typing a letter on the item starts a replacement; Enter saves; Escape cancels; Tab saves and moves on; leaving the field saves. An empty or invalid value keeps the editor open. Unchanged text ends editing without saving.

## Focus

- Combobox: DOM focus never leaves the input. Pressing an option must not blur it (prevent the default on pointer-down).
- Virtualized list: keep the row that holds focus rendered while it is scrolled out of view, or focus drops to `body`.
- Rename in place: focus the input when editing starts; when editing ends, return focus to the item, or to the nearest focusable ancestor (its row) if the control that started editing is gone.
- A log or chat never moves focus when content arrives.

## ARIA

- `listbox` containing `option`s; `aria-selected` on options; `aria-multiselectable="true"` on the root for multiple choice; `aria-disabled` on unavailable options.
- Combobox input: `role="combobox"`, `aria-expanded`, `aria-controls` = the list's id, `aria-activedescendant` = the highlighted option's id.
- Virtualized rows: `aria-setsize` and `aria-posinset` (a grid uses `aria-rowcount` / `aria-rowindex`) so the full length is announced.
- A chat or log: `role="log"` so new entries are announced.
- Find in page only sees rendered rows of a virtualized list: offer a filter, or keep off-screen text findable (`hidden="until-found"` stand-ins) if search matters.
- PySide6: `QAccessible.Role.List` / `ListItem`, states `selected`, `multiSelectable`, `extSelectable`.

## Logs that follow their end

- Follow new content only while the reader is at the bottom (within roughly 48 px). Scrolling up pauses following; scrolling back down or a "Jump to latest" button resumes it. Show that unseen content exists below.
- Content streamed word by word counts as new content.
- Loading older messages above keeps the reader's place.
- Opening an existing conversation may start where the reader left off instead of the end.

## Test

- Every key in the table, on a filtered list and an empty result.
- Combobox: `document.activeElement` stays the input while the highlight moves; `aria-activedescendant` points at the highlighted option.
- Virtualized: scroll a focused row away and back; focus is still on it. Select all / ranges include unrendered rows.
- Rename: Enter, Escape, Tab, blur, empty value, unchanged value; focus lands on the item after each.
- Log: new lines while at the bottom scroll; while scrolled up they do not.

## Nuxt UI / Reka UI

- `UListbox` (Reka `Listbox`: Up/Down, Home/End, Enter, Ctrl/Cmd+A selects all; `multiple`, `virtualize`).
- `USelectMenu` (Reka `Combobox`: Down/Up open the list from the input, Enter chooses, Escape closes and restores the selected value; `virtualize`). `UCommandPalette` (Reka `Listbox` with Fuse.js search; `virtualize`).
- `UChatMessages`: `shouldScrollToBottom` (initial scroll), `shouldAutoScroll` (follow while streaming, off by default), an auto-scroll button when scrolled up.
- Rename in place: Nuxt UI has none; use Reka `Editable` (Enter submits per `submit-mode`, Escape cancels, `activation-mode` can start on focus).
- Scroll-wheel picker: not provided. Build it from these rules.

## shadcn-vue

- `Command` (its docs link to Reka `Listbox`), `Combobox`, `Select`. Check the component docs for virtualization.
- No rename-in-place, log or wheel component: use Reka `Editable`, or build from these rules.

## GPUI Kit

- `List` (searchable, virtualized, `ListDelegate`), `VirtualList`, `Command`, `Select`, `Combobox`: component table in [gpui-kit SKILL.md](../../gpui-kit/SKILL.md); large data rules in [coding guides](../../gpui-kit/references/coding-guides.md#lists-tables-and-large-data). Check the component docs for which keys each provides.

## PySide6

- `QListView` / `QAbstractItemView`: arrows change the current item, Ctrl+Space toggles selection, typeahead via `keyboardSearch()`. Views paint only visible rows; on `QTreeView` set `uniformRowHeights` for large models.
- Rename in place: `editTriggers` defaults to `DoubleClicked | EditKeyPressed` (the platform edit key; `QTreeView` documents F2), Escape cancels.
- Log: before appending, note whether the scroll bar is at `maximum()`; only then scroll to the new maximum.
- Announce results ("12 matches") with `QAccessibleAnnouncementEvent` through `QAccessible.updateAccessibility()` (Qt 6.8+).
- Combobox with filtering: `QComboBox` / `QCompleter`; check the class docs for their keys.
