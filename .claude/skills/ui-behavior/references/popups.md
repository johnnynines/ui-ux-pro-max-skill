# Popups and layers

<!-- Adapted from vercel/ui@b5468c6 apps/docs/content/docs/core/behaviors/popups.mdx (Apache-2.0): rewritten as library-neutral rules, toolkit sections added. -->

Pick the smallest surface that fits:

| You need | Use |
| --- | --- |
| A short label or shortcut on hover/focus | Tooltip |
| A preview on hover/focus | Hover card |
| Interactive content beside a trigger | Popover (non-modal) |
| A list of actions | Menu |
| A choice from a list | Select / combobox ([lists.md](lists.md)) |
| A focused task or short form | Dialog (modal) |
| Confirming a consequential action | Alert dialog |
| Supplementary work from a screen edge | Sheet / drawer |

A role alone adds no behaviour: an alert dialog needs the alert-dialog pattern, not just `role="alertdialog"`.

## Keyboard

| Key | Does |
| --- | --- |
| Enter / Space on trigger | Open (and close) the popup |
| Escape | Close the **topmost** layer only. A menu inside a popover closes first, the popover on the next press |
| Tab / Shift+Tab | Modal: cycle inside the popup. Non-modal popover: move through its content and on out |
| Menu: Up/Down, Home/End, letters | Move the highlight, typeahead; Enter activates |
| Submenu: Right / Left | Open / close a submenu (swapped in RTL) |
| Tooltip | Shows on keyboard focus as well as hover; Escape hides it without moving focus |

## Focus

- On open, move focus into the popup: its first sensible control, or a named initial target. In a destructive confirmation it may be advisable to focus the least destructive action (the WAI-ARIA dialog pattern suggests this, it does not require it).
- On close by Escape or a Close/Done button, return focus to the trigger. If the trigger is gone, go to the next logical target, never `body`.
- An outside press closes a non-modal popup but leaves focus where the press put it.
- A modal popup makes the rest of the page inert. An untitled modal dialog takes its trigger's name.

## Dismissal

- Escape and an outside press dismiss; a choice made inside (picking an emoji, Check Out) closes it with its own reason. Keep the two distinguishable in your callbacks.
- With unsaved work, refuse Escape and outside presses, tell the user why, and still let explicit Close and the trigger close it.
- Persistent layers (toast region, media player) stay usable while a modal is open, and presses inside them do not dismiss other layers.
- Transient panels may also close when the window loses focus.
- Several triggers can share one popup (a person card per avatar): opening another trigger moves the popup and updates its content.

## Placement

- Place beside the anchor (side, alignment, offset), flip when there is no room, constrain to the available width/height, and follow the anchor while open. An anchor can be a point or a text selection.
- Render in the top layer (or a portal to `body`) so ancestors cannot clip it.

## ARIA

- Dialog: `role="dialog"` with `aria-modal="true"` when modal, `aria-labelledby` its title, `aria-describedby` its description. Confirmation: `role="alertdialog"`.
- Trigger: `aria-haspopup` (`menu`, `dialog`, `listbox`), `aria-expanded`, `aria-controls`.
- Menu: `menu` / `menuitem`, `menuitemcheckbox`, `menuitemradio` with `aria-checked`.
- Tooltip: `role="tooltip"`, referenced by the trigger's `aria-describedby`; never the only name of an icon button.
- PySide6: `QAccessible.Role` `Dialog`, `PopupMenu`, `MenuItem`, `ToolTip`; events `DialogStart`, `PopupMenuStart`.

## Test

- Open from the keyboard; focus is inside. Escape: closed, focus on the trigger.
- Press every button in each dialog, Cancel as well as the confirming one, and check the result and where focus lands.
- Modal: Tab and Shift+Tab never leave it. Nested: Escape closes inner then outer.
- Outside press; refused dismissal with unsaved work.
- Placement, flipping and top-layer stacking in a real browser (jsdom cannot show them).

## Nuxt UI / Reka UI

- `UModal`, `USlideover` (Reka `Dialog`: focus trapped when modal, Escape closes and focuses the trigger, `Title`/`Description` wire the name). `dismissible: false` blocks outside press and Escape and emits `close:prevent`.
- `UPopover` (Reka `Popover`, or `HoverCard` in hover mode; `modal`, `dismissible`). `UDropdownMenu`, `UContextMenu` (typeahead, submenus that follow reading direction). `UTooltip` (Reka `Tooltip`: opens on Tab focus without delay, Escape closes). `UDrawer` (swipe to close; `dismissible`, `handle-only`). `UToast`.
- Reka `AlertDialog` for confirmations.
- Programmatic open/await-result: `useOverlay` (Nuxt UI).

## shadcn-vue

- `Dialog`, `Alert Dialog`, `Sheet`, `Drawer` (`swipe-direction`), `Popover`, `Tooltip`, `Hover Card`, `Context Menu`, `Dropdown Menu`, `Menubar`: Reka-based code in your repo, with the Reka keyboard contract above.

## GPUI Kit

- `Dialog` via `window.open_dialog`, `AlertDialog` via `window.open_alert_dialog` (not overlay-closable, no close button), `Sheet` via `window.open_sheet`, `Popover`, `PopupMenu` / `DropdownMenu`, `Tooltip`, `Notification`: [gpui-kit SKILL.md](../../gpui-kit/SKILL.md), [overlay layers](../../gpui-kit/references/usage.md#overlay-layers-dialogs-sheets-notifications).
- Rules: [feedback and overlays](../../gpui-kit-design-guides/references/design-guides.md#feedback-and-overlays) (Escape dismisses the topmost dismissible layer; focus returns to the trigger; avoid stacking overlays). Focus trap pattern: [focus-handle.md](../../gpui-kit/references/gpui/focus-handle.md).

## PySide6

- `QDialog`: show modally with `open()` (or `exec()`); Escape calls `reject()`. To keep unsaved work, override `reject()` and ask first.
- `QMenu.popup()` / `exec()` for menus; `setToolTip()` on widgets for tooltips; `QMessageBox` for confirmations.
- After a dialog closes, check that focus is back on the trigger; if the trigger was deleted, call `setFocus()` on the next logical target.
