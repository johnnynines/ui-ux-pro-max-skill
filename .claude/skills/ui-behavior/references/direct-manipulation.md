# Direct manipulation

<!-- Adapted from vercel/ui@b5468c6 apps/docs/content/docs/core/behaviors/direct-manipulation.mdx and the pointer-drag sections of drag-and-drop.mdx (Apache-2.0): rewritten as library-neutral rules, toolkit sections added. -->

Moving and resizing objects, splitters and resizable sidebars, swipe actions, drag to dismiss, press-and-hold, repeat-while-held, 2-D pickers, ranges on a timeline, and previews you try before choosing. Every pointer gesture has a keyboard equivalent.

## Keyboard

| Widget | Keys |
| --- | --- |
| Movable object | Plain arrows move focus between objects (spatially); Alt+arrow nudges by one step, Shift adds ten steps |
| Resize handle | A focusable button named "Resize bottom right"; arrows move its edge (an edge handle along its own axis), Shift for larger steps |
| Splitter | Arrows move it; Home / End give the primary pane its minimum / maximum; Enter collapses and restores |
| Swipe actions | From the row, the arrow toward the hidden actions reveals them and focuses the first; Escape closes and returns to the row |
| Hold to confirm | Hold Space or Enter for the delay (about 500 ms) |
| Repeat button | Space / Enter steps once; held, it repeats at the pointer's pace |
| 2-D area | Arrows step, Shift ten steps, PageUp/PageDown move y by a tenth, Home/End x to its ends |
| Range on a track | Arrows along the track move it, Shift+those arrows move its end, arrows across tracks change track, Delete/Backspace remove; each key commits |
| Preview options | Arrows preview, Enter/Space choose, Escape returns to the chosen value |

- Horizontal values follow the text direction (RTL swaps Left/Right), except spatial focus moves, which follow the screen.
- Escape during any pointer drag restores the starting state.

## Pointer rules

- Drag threshold of a few pixels; `touch-action: none` on draggable surfaces; swipe rows use `touch-action: pan-y` and wait for horizontal movement so vertical scroll still works.
- Commit on release: the drag preview may go outside bounds or the snap grid; the committed value is snapped and clamped.
- A sidebar between collapsed and its minimum width never rests in between: past the threshold it eases toward the nearer of the two and shows which one release will pick.
- Swipe: past half the actions' width stays open; a flick opens or closes sooner; one row open at a time; a full swipe past a threshold (about 60%) performs the action and shows that before release. `start` actions sit on the leading side, mirrored in RTL.
- Drag to dismiss (toast, card): show "Release to dismiss" past the threshold, dragging back cancels, and keep a Dismiss button.
- Hold: cancel on moving more than about 10 px, a scroll, Escape, or focus leaving; a cancelled press does not click. Say "hold" in the label.
- Repeat: step on press, then after about 400 ms every 60 ms; pause while the pointer is off the button; stop at a bound; a screen reader click steps once.
- Preview while hovering or sliding a press across options; clear the preview when focus leaves the group.
- Zoomed canvas: divide pointer distance by the zoom scale.

## Focus

- Focus stays on the object being moved or resized, and on the handle being dragged.
- Closing swipe actions returns focus to the row. Hold and repeat end when focus leaves.

## ARIA

- Objects and handles are focusable with accessible names. Announce new positions and sizes after keyboard changes.
- Splitter: `role="separator"`, focusable, `aria-valuenow` / `aria-valuemin` / `aria-valuemax`, `aria-orientation`, `aria-controls` the primary pane.
- 2-D area: one `slider` thumb whose `aria-valuetext` describes both axes.
- Hidden swipe actions are `inert`. Drag previews are `aria-hidden`.
- PySide6: `QAccessible.Role` `Splitter`, `Grip`, `Slider`; announce with `QAccessibleAnnouncementEvent` (Qt 6.8+).

## Test

- Each key in the table, including Shift steps, bounds and Escape mid-drag.
- Pointer: below-threshold press is a click; release commits once, snapped.
- Hold released early does nothing; repeat stops at a bound.
- Swipe and drag-to-dismiss have a working button alternative.

## Nuxt UI / Reka UI

- `USplitter` (Reka Splitter parts `SplitterGroup`, `SplitterPanel`, `SplitterResizeHandle`: arrows, Home/End, Enter collapse/restore, RTL; the arrow step is the `SplitterGroup` prop `keyboardResizeBy`). `UDashboardPanel` has a `resizable` option.
- `USlider` (Reka `Slider`). Reka `SliderArea` is a 2-D picker: arrows, Shift for larger steps, Home/End for x, PageUp/PageDown for y; its y grows downward unless `invertedY`.
- `UDrawer` and `UToast` handle swipe to dismiss (`UDrawer`: `dismissible`, `handle-only`).
- Free move/resize of boxes, swipe row actions, hold to confirm, repeat buttons and timeline ranges are not provided: build them from these rules.

## shadcn-vue

- `Resizable` (Reka `SplitterGroup` / `SplitterPanel` / `SplitterResizeHandle`, documented with keyboard support), `Slider`, `Drawer` (`swipe-direction`). The rest as above.

## GPUI Kit

- `Resizable` split panes (`h_resizable`, `v_resizable`, `ResizableState`) and `Slider`: [gpui-kit SKILL.md](../../gpui-kit/SKILL.md). Check the component docs for their keys. Pointer rules: [design guides, pointer conventions](../../gpui-kit-design-guides/references/design-guides.md#pointer-conventions).

## PySide6

- `QSplitter`: its docs describe no keyboard resizing. Add actions that call `setSizes()`, and decide `childrenCollapsible`.
- `QSlider` for one value. Repeat buttons: `QAbstractButton.setAutoRepeat(True)` with `autoRepeatDelay` / `autoRepeatInterval`.
- Movable objects on a canvas: handle keys in `keyPressEvent` with `setFocusPolicy(Qt.StrongFocus)`; check the `QGraphicsView` docs if you use it.
