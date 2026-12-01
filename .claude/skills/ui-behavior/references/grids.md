# Grids

<!-- Adapted from vercel/ui@b5468c6 packages/core/skills/ui-sdk/references/patterns.md and the grid sections of apps/docs/content/docs/core/behaviors/focus.mdx (Apache-2.0): rewritten as library-neutral rules, toolkit sections added. -->

Choose the structure first:

- Choices in two dimensions (emoji, colour swatches, dates): a named `grid` of `row`s of `gridcell`s. Not plain buttons.
- Every row has the same columns (calendar, data grid, spreadsheet): navigate by row and column.
- Items that wrap into rows (emoji, swatches): a flowing grid; navigate by index and the column count.
- One dimension only: a `listbox` of `option`s ([lists.md](lists.md)).

## Keyboard

| Key | Does |
| --- | --- |
| Left / Right | Previous / next cell; **swapped in RTL** |
| Up / Down | Same column, previous / next row |
| Home / End | First / last cell of the row |
| Ctrl/Cmd+Home / End | First / last cell of the grid |
| PageUp / PageDown | Move a page of rows |
| Shift+arrows | Extend a range ([selection.md](selection.md)) |

- At an edge, the arrow is still handled (focus stays put) so the page does not scroll.
- Flowing grid: Down from a column the short last row lacks lands on that row's last item.
- Find cells by stable id (`row:col`), not by array index, so sorting and filtering do not break focus.
- Typing in a grid can jump to its search field: focus the field on keydown without preventing the default, so the character lands there. Check this in a real browser.

## Focus

- One tab stop: the active cell. Before the grid is entered, Tab lands on the first cell that is not disabled, row by row.
- Disabled cells are skipped by navigation.
- Keep the active cell visibly marked after focus leaves the grid.
- Virtualized rows: scroll the target row into view (render it) before moving focus there.

## ARIA

- `grid` > `row` > `gridcell`, with an accessible name on the grid. Header cells: `columnheader` / `rowheader`.
- `aria-selected` on selected cells or rows; `aria-disabled` on unavailable cells.
- Virtualized: `aria-rowcount` on the grid and `aria-rowindex` on rows.
- PySide6: `QAccessible.Role` `Table`, `Row`, `Cell`, `ColumnHeader`, `RowHeader`.

## Test

- Every key, from a middle cell, each edge and each corner; Left/Right once in RTL.
- Exactly one tabbable cell; Tab in lands on the first enabled cell.
- Down into a short last row of a flowing grid.
- Virtualized: PageDown past the rendered rows; focus lands on a real cell.

## Nuxt UI / Reka UI

- `UCalendar` (Reka `Calendar`): arrows move between dates and across months, Home/End go to the week's first/last day, PageUp/PageDown change month, Space/Enter select.
- `UTable` (TanStack Table): selectable rows are focusable with a visible outline; cell-by-cell arrow navigation is not documented. For a data grid, add these rules.
- Emoji or swatch pickers: not provided; build a flowing grid from these rules.

## shadcn-vue

- `Calendar` and `Range Calendar` (Reka-based). `Data Table` documents no keyboard navigation between cells: fill the gap.

## GPUI Kit

- `DataTable` (`TableState`, `TableDelegate`), `Table`, `Calendar`: [gpui-kit SKILL.md](../../gpui-kit/SKILL.md), [coding guides: lists, tables, and large data](../../gpui-kit/references/coding-guides.md#lists-tables-and-large-data). Check the component docs for cell navigation keys.

## PySide6

- `QTableView` gives the `QAbstractItemView` keys: arrows, PageUp/PageDown, Home/End, Shift+arrows with `ExtendedSelection`, Ctrl+Space. Disable `tabKeyNavigation` if Tab should leave the table rather than move between cells.
- Copy and paste of blocks is yours (see [selection.md](selection.md)).
