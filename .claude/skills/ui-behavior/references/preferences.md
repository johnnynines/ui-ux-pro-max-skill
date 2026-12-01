# Preferences

<!-- Adapted from vercel/ui@b5468c6 apps/docs/content/docs/core/behaviors/preferences.mdx (Apache-2.0): rewritten as library-neutral rules, toolkit sections added. -->

User choices that outlive a page: colour scheme, density, a sidebar left open, a preferred package manager.

## Keyboard

- A preference is set with a standard control and its standard keys: a radio group or segmented toggle (arrows, [focus.md](focus.md)), a select, a switch (Space).
- A three-way colour scheme (System / Light / Dark) is a radio group, select or menu, not a two-state toggle that hides "System".

## Focus

- Changing a preference never moves focus and never remounts the control that changed it.

## ARIA

- The control names the preference and shows the current value. An icon-only theme button needs a name; a two-state toggle uses `aria-pressed`.
- Content shown in several versions (one per value, toggled by CSS) keeps one accessible name on its container.
- PySide6: standard widgets (`QComboBox`, `QRadioButton`, `QCheckBox`) already expose role and state; set `accessibleName` on icon-only buttons.

## Rules

- Each preference has a fixed list of allowed values and a default. A missing or invalid saved value uses the default.
- Saving can fail (blocked or full storage): the choice still applies for the session.
- Choices sync across tabs (or windows) that share the storage.
- Colour scheme: store `system | light | dark`; resolve `system` from the OS; an explicit Light/Dark choice holds when the OS changes. Set the CSS `color-scheme` so form controls and scrollbars follow.
- Style from one attribute or class on `<html>` (or the subtree the preference covers), so CSS can apply it before JavaScript runs.
- Server rendering: apply a stored choice before first paint (inline script or a cookie the server reads) to avoid a flash; create per-request state on the server so visitors never share choices.

## Test

- Set, reload: the choice holds. Corrupt the stored value: the default applies.
- System mode follows an OS scheme change; explicit Light/Dark does not.
- No flash of the wrong theme on first load (real browser, SSR build).
- Storage disabled: the control still works for the session.

## Nuxt UI / Reka UI

- Nuxt UI registers `@nuxtjs/color-mode` automatically and ships `UColorModeButton`, `UColorModeSwitch`, `UColorModeSelect` (extends `USelectMenu`), `UColorModeImage`, `UColorModeAvatar`; build custom controls with `useColorMode()`. Other preferences: your own storage (a cookie when the server must render with it).
- Reka UI has no preference helpers.

## shadcn-vue

- Nuxt: install `@nuxtjs/color-mode`, set `colorMode: { classSuffix: '' }`, and build the toggle on `useColorMode()`, setting `colorMode.preference` to `'light'`, `'dark'` or `'system'`.

## GPUI Kit

- Theme switching: [usage, switch theme](../../gpui-kit/references/usage.md#switch-theme); colour and theme rules: [design guides](../../gpui-kit-design-guides/references/design-guides.md#color-and-themes). Persisting the choice is the application's job.

## PySide6

- Colour scheme: `QGuiApplication.styleHints().colorScheme()` follows the system; `setColorScheme()` overrides it (a hint not every platform honours), `unsetColorScheme()` follows the system again; listen to `colorSchemeChanged`. Handle `PaletteChange` to update app-specific colours.
- Persist choices with `QSettings`; validate the stored value against the allowed list on read.
