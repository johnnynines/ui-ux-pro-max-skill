# Motion

<!-- Adapted from vercel/ui@b5468c6 apps/docs/content/docs/core/behaviors/motion.mdx (Apache-2.0): rewritten as library-neutral rules, toolkit sections added. -->

Motion follows state: state changes, the transition runs, and an element stays present until its exit finishes. Motion explains a change; it is never the only way to see it.

## Keyboard

- Motion adds no keys. A disclosure trigger (accordion header, "Show more") toggles with Enter / Space.
- Keys never wait for an animation: a second press during a transition reverses it from where it is.
- Every gesture-driven result has a key or button path: a fling-to-speed control also takes Left/Right, pull-to-refresh also has a Refresh button, a radial stroke menu also takes clicks.

## Focus

- If focus is inside a panel that is closing, move it to the trigger before the panel hides.
- An element that is animating out is no longer interactive: inert and out of the tab order.
- Exit waits for running animations, with a timeout so a stuck animation cannot keep an element mounted.

## ARIA

- Disclosure trigger: `aria-expanded`, `aria-controls` the panel.
- Closed content is `hidden`. To keep it searchable, use `hidden="until-found"` and open the section when the browser finds a match; keep a visible control to open it either way.
- PySide6: `QAccessible.State` `expanded` / `collapsed`, and `animated` for animated objects.

## Rules

- **Reduced motion:** with `prefers-reduced-motion: reduce` jump to the end state (or a short fade). Scroll-snap wheels jump instead of gliding.
- Animate height by measuring the content, then switch to `auto` once open. Prefer opacity and transform to layout changes.
- An initially open panel mounts open without animating; "open all" can skip the animation.
- Gestures: read velocity on release from recent samples, and treat a pointer held still before release as zero velocity. Past an edge, resist increasingly (rubber band). A direction stroke ignores a small dead zone (about 18 px) before choosing.
- Springs: damping 1 settles without bounce; below 1 bounces. Consider both position and velocity before treating a spring as settled.
- Interrupted motion reverses from the current value, not from an old endpoint.

## Test

- With reduced motion emulated, every state change lands at once and nothing depends on an animation event.
- After closing, the element is removed (or hidden) once its exit ends; focus is on the trigger, not `body`.
- Find in page opens a closed section that contains the match (in a supporting browser).

## Nuxt UI / Reka UI

- Reka `Presence` keeps an element mounted until its CSS animation or transition ends (`forceMount` to keep it rendered). Reka `Collapsible` / `Accordion` expose `--reka-collapsible-content-height` / `--reka-accordion-content-height` for height animation; `unmountOnHide: false` keeps closed content in the DOM.
- Nuxt UI component themes use Tailwind `motion-reduce:` variants (for example in `UTree` and `UEditorDragHandle`). Your own transitions need `motion-reduce:` too.

## shadcn-vue

- Accordion and Collapsible are Reka-based code in your repo: the same Reka CSS variables apply. Check the generated classes for a reduced-motion rule and add one if missing.

## GPUI Kit

- [Design guides: motion](../../gpui-kit-design-guides/references/design-guides.md#motion): short transitions for appearance, dismissal and expansion; honour reduced motion; motion policy lives in the styled/application layer; interruptions reverse from the sampled value.

## PySide6

- Reduced motion: `QGuiApplication.styleHints().accessibility().motionPreference()` returns `Qt.MotionPreference.ReducedMotion` or `NoPreference`, with `motionPreferenceChanged` (Qt 6.10+). Skip the animation or set its duration to 0 when reduced.
- `QPropertyAnimation` defaults to 250 ms.
