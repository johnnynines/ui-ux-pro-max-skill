# Trees

<!-- Adapted from vercel/ui@b5468c6 apps/docs/content/docs/core/behaviors/trees.mdx (Apache-2.0): rewritten as library-neutral rules; keyboard table from the WAI-ARIA tree view pattern as documented by Reka UI; toolkit sections added. -->

File trees, outlines, navigation hierarchies and checkbox trees. Only rows whose ancestors are all open are visible and focusable.

## Keyboard

| Key | Does |
| --- | --- |
| Down / Up | Next / previous visible item |
| Right | Closed branch: open it, focus stays. Open branch: focus its first child. Leaf: nothing |
| Left | Open branch: close it. Child that is a leaf or closed: focus its parent. Top-level leaf or closed: nothing |
| Home / End | First / last visible item |
| Enter / Space | Select or activate the item (checkbox trees: toggle) |
| Letters | Typeahead over visible items |
| `*` | Expand all siblings (Qt: the current item and all its descendants) |

In RTL, Right and Left swap.

## Focus

- One tab stop for the whole tree ([focus.md](focus.md)).
- Collapsing a branch that contains focus moves focus to that branch.
- A disabled item can still take focus; selection and activation are blocked.
- In nested markup, key and click events bubble through parent items: a parent's handler acts only when the closest `treeitem` to the event target is its own element.
- Virtualized tree: bring the target row into view before moving focus to it.

## ARIA

- `role="tree"` (named, with `aria-multiselectable` if needed) containing `treeitem`s; child containers in nested markup are `role="group"`.
- Each item: `aria-level`, `aria-posinset`, `aria-setsize` (all count from 1). Flat or virtualized rendering must set them explicitly.
- `aria-expanded` on branches only, never on leaves. A branch whose children are not loaded yet is still a branch (`aria-expanded="false"`).
- `aria-selected`, or `aria-checked` for checkbox trees, where a partly checked branch is `aria-checked="mixed"`.
- PySide6: `QAccessible.Role` `Tree` / `TreeItem`; states `expandable`, `expanded`, `collapsed`, `checkStateMixed`.

## Checkbox trees

- Checking a branch checks its descendants; a branch with some checked descendants is mixed.
- Decide how the value is stored: checked leaves (default), outermost fully checked nodes ("trunk"), every fully checked node, or each node independently with no cascade or mixed state.
- Locked nodes keep their state and protect their descendants; a branch can stay mixed because of a locked child, and pressing it again unchecks its editable descendants.

## Test

- Each key from a closed branch, an open branch, a leaf, a child and a top-level item; once in RTL.
- `*` and typeahead, if the tree offers them: with Reka `Tree` / `UTree` these are your code, so test them as your own.
- `aria-level` / `aria-posinset` / `aria-setsize` on a nested item; no `aria-expanded` on leaves.
- Collapse a branch while a descendant has focus: focus moves to the branch.
- Checkbox tree: check a branch, uncheck one child (branch is mixed), locked child stays unchanged.

## Nuxt UI / Reka UI

- `UTree` wraps Reka `Tree`, which implements the keyboard table above except `*` and typeahead (its docs list neither; add them if you need them). PageUp/PageDown also act as Home/End. It supports RTL, `multiple`, and a `TreeVirtualizer` (`virtualize` in Nuxt UI).
- Checkbox trees: `propagate-select` (and `bubble-select` in Nuxt UI); Reka exposes `isIndeterminate` per item for the mixed checkbox. Locked nodes are yours.
- `nested: false` renders a flat list with indentation (used for virtualization and drag and drop).

## shadcn-vue

- No tree component. Use the Reka `Tree` part directly, imported from `reka-ui` or `radix-vue` (see top of this skill; shadcn-vue is built on it) and style it like the rest of the kit.

## GPUI Kit

- `Tree` (`TreeState`, `TreeItem`, `TreeEntry`): [gpui-kit SKILL.md](../../gpui-kit/SKILL.md). Check the component docs for its keys against the table above and fill any gap with actions ([action.md](../../gpui-kit/references/gpui/action.md)).

## PySide6

- `QTreeView` documents: Up/Down, Left collapses, Right expands (Minus/Plus the same), Asterisk expands the item and all its children, PageUp/PageDown, Home/End, F2 edits, Escape cancels editing.
- Its docs do not say Left moves to the parent or Right moves into the first child: verify in your app and add them in `keyPressEvent` if missing.
- Checkable items come from the model (`Qt.ItemIsUserCheckable`, `Qt.CheckStateRole`); check the model docs for automatic tristate parents.
