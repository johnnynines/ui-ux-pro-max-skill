# Testing interaction

<!-- Adapted from vercel/ui@b5468c6 packages/core/skills/ui-sdk/references/testing.md (Apache-2.0): that library's test helpers removed, rules kept, toolkit sections added. -->

## Test what you built, not what the library tests

- An interface built from library components: test the wiring. Names, values, callbacks, what submits, where focus lands. Do not re-test the component's own keys.
- A new component or a gap you filled: test every key and every state.

Wiring includes what a person does with the keyboard:

- Press Space on every switch and checkbox you placed, not just one.
- Closing each dialog or menu returns focus where it should.
- Press every button in every dialog, Cancel as well as the confirming one, and check what happened.
- Submit each required field empty.
- Assert each button's accessible name in the page's own markup, not in a fixture.
- Assert that state attributes you do not set (`aria-disabled`, `aria-current`) are absent.
- The same applies when adding tests to existing code: tests that pass on a broken page do not count.

## A composite widget

- Both arrow directions, Home/End, Space and Enter.
- Exactly one item is tabbable.
- Every state attribute you set (`aria-selected`, `aria-expanded`, `aria-current`, `aria-disabled`).
- Once with `dir="rtl"`; once rendered on the server if the app uses SSR.
- What screen readers are told (live-region text after a move, a selection, a drop).

## Break it on purpose

For each key behaviour, break it (return early, skip a call), run the tests, confirm one fails, restore the file. A test that still passes tests nothing. Report how many breaks the tests caught. When a page uses the component, break the page too (a Back button that no longer moves focus, a missing name).

## jsdom gaps (web unit tests)

jsdom lacks APIs that popups and layout use. Before anything opens, assign stubs in the test setup (assign, do not `??=`: jsdom has some of these without the parts that matter): `HTMLElement.prototype.showPopover` / `hidePopover`, `Element.prototype.getAnimations` (return `[]`), `scrollIntoView`, `checkVisibility` (return `true`), `getClientRects`, `document.elementFromPoint` / `elementsFromPoint`, and a no-op `ResizeObserver`.

- State that arrives a moment later (focus moving into a menu, a tooltip-derived name): wait for it (`findByRole`, or the framework's flush), do not assert synchronously.
- Name your own status regions and query them by name.
- Form reset and the values a form submits: check in a real browser.

## A real browser

Check what jsdom cannot: top-layer popups and their placement, layout, a key that moves focus so the next typed character lands in another field, typeahead timing. A browser tool's "type" may insert text without key events, so press real keys when testing keyboard handling. Tab through the whole interface once: every control reachable and named.

**Contrast:** measure text and boundary colours in every reachable state (hover, focus, selected, disabled, open, invalid) and each theme. Measure the painted colours, not the ones you set (tints, gradients and sliding indicators change what is behind the text), in a visible window after animations finish.

## Nuxt UI / Reka UI and shadcn-vue

- Unit: Vitest with jsdom and `@testing-library/vue` (or the project's existing runner). Query by role and name; use `userEvent` keyboard input rather than dispatching events.
- Real browser: Playwright. Tauri apps: test the web layer the same way.

## GPUI Kit

- [Testing](../../gpui-kit/references/gpui/test.md): `#[gpui_kit::test]`, queries by accessibility label and AccessKit role ([inspect accessibility targets](../../gpui-kit/references/gpui/test.md#inspect-accessibility-targets-and-individual-events)). An accessible label proves the name, not that text was drawn.
- [Coding guides: testing strategy](../../gpui-kit/references/coding-guides.md#testing-strategy): cover pointer and keyboard activation, disabled behaviour, focus movement and event order; through the accessibility tree by role, label, value, enabled state, focus and selection.

## PySide6

- `QtTest.QTest`: `keyClick`, `keyClicks`, `keyPress`, `mouseClick`, `qWaitForWindowExposed` (present in PySide6 6.12). Assert `QApplication.focusWidget()`, the view's `currentIndex()` and `selectionModel()`, and `accessibleName()`.
- Run once with `QGuiApplication.setLayoutDirection(Qt.RightToLeft)` for widgets with custom Left/Right handling.
