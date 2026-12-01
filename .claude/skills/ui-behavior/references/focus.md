# Focus and keys

<!-- Adapted from vercel/ui@b5468c6 apps/docs/content/docs/core/behaviors/focus.mdx and packages/core/skills/ui-sdk/references/patterns.md (Apache-2.0): rewritten as library-neutral rules, toolkit sections added. -->

A composite widget (toolbar, radio group, tab list, listbox, menu, stepper, grid) is one Tab stop. Arrows move inside it; Tab leaves it.

## Keyboard

| Key | Does |
| --- | --- |
| Tab / Shift+Tab | Enter the group on its tab-stop item; leave the group in one press |
| Left / Right | Previous / next item in a horizontal group. **In RTL they swap**: Left moves to the next item |
| Up / Down | Previous / next item in a vertical group (both pairs for a group laid out in two directions) |
| Home / End | First / last item, in document order |
| Enter / Space | Activate the focused item |
| Printable characters | Typeahead: focus the next item whose label starts with the typed text |

- Wrapping past the ends is a per-widget choice (menus wrap; say so in the spec).
- Leave Ctrl, Alt and Cmd combinations alone so other shortcuts work.
- Custom layouts choose their own targets: a keypad moves a whole row on Up/Down and one item on Left/Right.
- Spatial layouts (a board of notes, a map) move to the nearest item in the arrow's direction. There Left always means screen-left, even in RTL.
- Typeahead: repeating one letter cycles through matches; letters typed within a short pause build one query; Space continues an active query instead of activating.

## Focus

- **Which item holds the tab stop.** By default the last focused item, so Tab returns there. In a radio group (selection follows focus) it is the selected item.
- **Disabled items.** In toolbars and menus keep them focusable with `aria-disabled` so they can be found, and make the press handler ignore them; a native `disabled` button cannot take focus. Prefer an enabled item as the initial tab stop. Items that are hidden (inside a closed branch) are skipped entirely.
- **Added items.** Focus a newly added item (a new tag) once it renders. If the user has moved focus elsewhere meanwhile, leave it there.
- **Removed items.** When the focused item is removed, focus the item that took its place, else the previous one. Never leave focus on `body`. Do not pull focus back from something that has taken it since, such as a dialog.
- **Moved items.** When an item moves to another list and is re-rendered as a new element, focus follows it.
- **Shortcuts from elsewhere.** A shortcut used while focus is in an editor (Ctrl/Cmd+U for Underline) may update the toolbar's remembered tab stop without moving focus.
- **Stepper.** A list of buttons with one tab stop; the current step has `aria-current="step"`; a step not yet reachable is `aria-disabled`. Not radio or tab roles.
- **Mobile input hints.** Give each field the right keyboard and autofill: `inputmode` (`email`, `tel`, `numeric`, `decimal`, `search`), `enterkeyhint` (`next` while more fields follow, `done` on the last), `autocomplete` (`email`, `tel`, `one-time-code`, `name`, `username`, `postal-code`, `current-password`, `new-password`), and `autocapitalize="none"`, `autocorrect="off"`, `spellcheck="false"` on addresses, codes and usernames. They are hints: keep the field's `type` and validation.

## ARIA

- Roving tabindex: `tabindex="0"` on the tab-stop item, `-1` on the rest. When focus must stay in an input instead, use `aria-activedescendant` (see [lists.md](lists.md)).
- The group has a role and a name: `toolbar` (add `aria-orientation="vertical"` if vertical), `radiogroup`, `tablist`, `listbox`, `menu`, `grid`.
- Focusable but unavailable items: `aria-disabled="true"`.
- PySide6: these map to `QAccessible` roles (`ToolBar`, `List`, `PageTabList`...) and `accessibleName`; see the PySide6 section.

## Test

- Exactly one item is tabbable at any time; Tab enters on it, one Tab leaves the group.
- Both arrow directions, Home, End, and the ends (wrap or stop), once with `dir="rtl"`.
- Disabled items: reachable by arrows if that is the design, and pressing them does nothing.
- Remove the focused item: the active element is the neighbour, not `body`.
- Typeahead: one letter, the same letter repeated, a two-letter query, a pause.

## Nuxt UI / Reka UI

- Nuxt UI 4 has no general toolbar component; use Reka UI `Toolbar` (Tab focuses the group, arrows follow `orientation`, Home/End, Space/Enter activate). For other groups, Reka's `RovingFocusGroup` / `RovingFocusItem` utility gives arrows, `loop`, `orientation` and unfocusable items.
- `URadioGroup`, `UTabs`, `UToggleGroup` and menus already manage their own tab stop. `UDropdownMenu` (Reka `DropdownMenu`) has typeahead.
- RTL: Reka primitives read `dir` from `ConfigProvider`; in Nuxt UI, `UApp` takes `dir` from the active locale.
- Not provided: focus recovery after a focused item is removed, focus following a moved item. Fill that gap.

## shadcn-vue

- No toolbar component. Compose Reka UI `Toolbar` (shadcn-vue is built on Reka UI). Radio Group, Tabs, Toggle Group, Dropdown Menu and Menubar are Reka-based code in your repo.
- Same gaps as above.

## GPUI Kit

- A focus handle is a Tab stop only when built with `cx.focus_handle().tab_stop(true)`; Tab order is tree order, `tab_index` reorders inside a `tab_group`. A focused element gets `ClickEvent::Keyboard` for Enter/Space: [focus-handle.md](../../gpui-kit/references/gpui/focus-handle.md).
- Arrow keys inside a group are actions bound under a `key_context`: [action.md](../../gpui-kit/references/gpui/action.md).
- Checklist: [design guides, accessibility checklist](../../gpui-kit-design-guides/references/design-guides.md#accessibility-checklist). RTL behaviour is not documented in the vendored skills: check the component docs.

## PySide6

- A custom widget that handles keys needs `setFocusPolicy(Qt.StrongFocus)` (the `QWidget` default is `Qt.NoFocus`). Order Tab stops with `QWidget.setTabOrder`; delegate focus with `setFocusProxy`.
- Item views (`QListView`, `QTreeView`, `QTableView`) already give arrows, Home/End, PageUp/PageDown and typeahead through `keyboardSearch()` (default `Qt.MatchStartsWith | Qt.MatchWrap`).
- RTL: `QGuiApplication.setLayoutDirection(Qt.RightToLeft)`; in your own `keyPressEvent`, swap Left/Right when `isRightToLeft()` is true.
- After removing the current row, set the current index to the neighbour yourself.
- ARIA equivalent: set `accessibleName` / `accessibleDescription`; a custom widget exposes its role and states through a `QAccessibleInterface` registered with `QAccessible.installFactory`.
