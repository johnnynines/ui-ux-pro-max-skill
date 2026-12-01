# Selection

<!-- Adapted from vercel/ui@b5468c6 apps/docs/content/docs/core/behaviors/selection.mdx and packages/core/skills/ui-sdk/references/patterns.md (Apache-2.0): rewritten as library-neutral rules, toolkit sections added. -->

Choosing items, extending ranges, selecting all, drawing a rectangle, and selecting blocks of cells. Pair with [focus.md](focus.md) for moving between items.

## Keyboard

| Input | Single | Multiple |
| --- | --- | --- |
| Arrows | Move focus (selection follows focus only in radio-like widgets) | Move focus |
| Space | Choose; on the chosen item, clear it if clearing is allowed | Toggle the focused item |
| Enter | Continue with the chosen item (submit, open) | Same |
| Shift+Arrows | - | Extend from the anchor to the new item |
| Ctrl/Cmd+A | - | Select every selectable item, or clear if all are selected (prevent the browser's select-all) |
| Click | Choose | Choose only this item |
| Shift+click | - | Range from the anchor |
| Ctrl/Cmd+click | - | Toggle this item |

- **Anchor**: the last item chosen or toggled without Shift. When arrows move focus without selecting (a table with a checkbox column), move the anchor with focus.
- A range adds to what was selected when the anchor was set; replacing the selection with the range is a design option.
- Unselectable items are skipped by toggle, range and select-all, but that does not pin them: if some items must stay selected, enforce it where the value is saved.
- Ranges and select-all cover the full list, including rows a virtualized list has not rendered.

**Rectangle (lasso):** drag from empty space to select what the rectangle touches; Shift adds to the existing selection; Escape before release cancels and keeps the old selection. The selection changes once, on release.

**Cell ranges:** Shift+arrows (or drag) extend from the active cell; a move without Shift clears the range; Shift+Space selects the range's rows, Ctrl+Space its columns, Ctrl+A every cell, Escape clears. Copy writes the block as tab-separated text; paste fills from the top-left selected cell and stops at the grid's edges.

## Focus

- Selecting never moves focus by itself. Focus stays on the active cell while a range grows, and the lasso leaves focus where it was.
- Selection from code (buttons that select a column) changes the range, not focus.

## ARIA

- `aria-selected` on `option`, `row`, `gridcell` or `treeitem`; `aria-multiselectable="true"` on the root when many can be chosen. Checkbox-style selection uses `aria-checked`.
- The lasso rectangle is `aria-hidden="true"`. After a lasso or keyboard range, announce the result ("3 photos selected", "Rows 2 to 4, columns 1 to 3 selected") in a polite live region.
- PySide6: `QAccessible.State` `selected`, `selectable`, `multiSelectable`, `extSelectable`.

## Test

- Click, Shift+click, Ctrl/Cmd+click, Space, Shift+Arrows, Ctrl/Cmd+A twice; the value after each.
- Anchor: Shift-range after moving focus without selecting starts from the focused item.
- Unselectable items survive select-all and ranges.
- Lasso: Escape mid-drag restores the old selection; the value changes once on release.
- Cell range: each shortcut; copy produces tab-separated text; paste near an edge is clipped.

## Nuxt UI / Reka UI

- `UListbox` / Reka `Listbox`: `multiple`, Ctrl/Cmd+A selects all. `UTree` / Reka `Tree`: `multiple`.
- `UTable` (TanStack Table): row selection through a checkbox column; selectable rows get a focus-visible outline. Shift-click ranges, Ctrl/Cmd+A and keyboard row selection are not documented: fill the gap.
- Lasso and cell ranges: not provided.

## shadcn-vue

- `Data Table` (TanStack Table): a checkbox column, header checkbox selects all rows on the page. Keyboard navigation, Shift ranges and virtualization are not documented: fill the gap.
- For listbox-style multiple choice use Reka `Listbox`.

## GPUI Kit

- `List`, `DataTable`, `Tree` own selection through their state and delegates: [gpui-kit SKILL.md](../../gpui-kit/SKILL.md). Check the component docs for range and select-all keys. Selected state must stay distinct from hover: [interaction states](../../gpui-kit-design-guides/references/design-guides.md#interaction-states).

## PySide6

- `QAbstractItemView.setSelectionMode(ExtendedSelection)` gives click / Ctrl+click toggle / Shift+click range and drag-select; arrows select, Ctrl+Arrows move without selecting, Shift+Arrows extend, Ctrl+Space toggles.
- Copy/paste of cell blocks is yours: handle `QKeySequence.Copy` / `Paste` on the view and build tab-separated text from `selectedIndexes()`.
- Lasso on a custom canvas: check `QGraphicsView` / `QRubberBand` docs.
