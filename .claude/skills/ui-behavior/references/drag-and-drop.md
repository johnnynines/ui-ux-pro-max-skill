# Drag and drop

<!-- Adapted from vercel/ui@b5468c6 apps/docs/content/docs/core/behaviors/drag-and-drop.mdx (Apache-2.0): rewritten as library-neutral rules, toolkit sections added. -->

Reordering a list or grid, nesting rows in a tree, moving items between lists or board columns. Freely positioned objects are in [direct-manipulation.md](direct-manipulation.md).

Every drag needs a keyboard path. A menu action ("Move to top", "Move to Done") is the minimum; pick-up-and-move is better.

## Keyboard

| Key | Sortable list / grid | Tree | Between lists |
| --- | --- | --- | --- |
| Space / Enter | Pick up the focused item; again to drop | Same | Same |
| Up / Down | Move one place (grid: one row) | Move among rows | Move within the list |
| Left / Right | Horizontal list or grid: one place, **swapped in RTL** | Outdent / indent | Previous / next list |
| Home / End | To either end | - | - |
| Escape | Cancel: restore the original order | Same | Same |
| Tab | Cancel and continue through the page (a convention from the source library, not a WAI-ARIA rule) | Same | Same |

- Before pickup, arrows move focus as usual; after pickup they move the item.
- Tree: moving a parent moves its subtree; depth is limited by the rows around the insertion point and by any maximum depth; a move never changes a neighbour's parent.
- Rules: a destination can refuse (a column limited to two cards); a disabled item cannot be picked up, but others can move past it.

## Pointer

- Start only after a few pixels of movement, so clicks still click. A press that never passed the threshold is not a move.
- `touch-action: none` on drag surfaces where dragging beats scrolling.
- An item with its own controls (checkbox, menu) gets a separate drag handle button; a press already handled by a control does not start a drag.
- In a scrolling list drag a copy above the page (hidden from assistive tech, ids stripped) so it is not clipped, and auto-scroll near the scroller's edges.
- A selected group moves together, keeps its order, and leaves disabled items behind.
- Escape during a pointer drag cancels it too.

## Focus

- Focus stays on the moved item during and after the move, including when it is re-rendered in another list.
- After a cancel, focus is on the item in its original place.

## ARIA

- Announce pickup, each move ("Moved to position 3 of 7", "Moved to Doing"), drop and cancel in a live region; the source uses assertive announcements.
- Point each draggable item's `aria-describedby` at short keyboard instructions. `aria-roledescription` ("sortable item") is optional. `aria-grabbed` / `aria-dropeffect` are deprecated: do not use them.
- A sortable listbox can mark the picked-up item with `aria-selected`.
- PySide6: announce with `QAccessibleAnnouncementEvent` (Qt 6.8+); `QAccessible.State.movable` exists for movable objects.

## Test

- Keyboard: pick up, move each direction, Home/End, drop; the saved order. Escape and Tab restore the original order.
- Announcements fire for pickup, move, drop, cancel.
- Focus is on the moved item after drop, also across lists.
- Pointer: a click on a row does not move it; a checkbox in a row toggles without picking it up.
- Refused destination and disabled item.

## Nuxt UI / Reka UI

- `UTree` and `UTable` docs show reordering with VueUse `useSortable` (Sortable.js); the tree must use `nested: false`. Those examples are pointer-only: add the keyboard pickup, announcements and focus rules yourself, or offer "Move up/down/to" items in a `UDropdownMenu`.
- `UEditorDragHandle` reorders blocks inside `UEditor` only.
- Reka UI has no drag-and-drop primitive; its Tree docs link an example built on pragmatic-drag-and-drop.

## shadcn-vue

- No drag-and-drop component: same as above, with the keyboard path and announcements on you.

## GPUI Kit

- No reorder component is listed in [gpui-kit SKILL.md](../../gpui-kit/SKILL.md); check the GPUI element docs for drag events before building one. Bind the keyboard path as actions ([action.md](../../gpui-kit/references/gpui/action.md)).

## PySide6

- Item views: `setDragDropMode(QAbstractItemView.InternalMove)` accepts moves only from the view itself; the model must support drag and drop.
- Qt gives no keyboard reordering: add `QAction`s (with shortcuts and in the context menu) that move the current row with `QAbstractItemModel.moveRows()` and keep it current, then announce the new position.
