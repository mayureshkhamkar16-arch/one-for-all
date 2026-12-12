# CSS: patterns
Load with rules/css.md when the task touches patterns.

## Do
- Define design tokens as custom properties on `:root` (`--space-2`, `--color-text`, `--radius-md`) and use them everywhere.
- Write mobile first: base styles for small screens, then `@media (min-width: 48rem)` to add layout.
- Use container queries (`container-type: inline-size` with `@container (min-width: 30rem)`) for components that live in different column widths.
- Use grid for two-dimensional layout and flex for one row or column; use `gap` instead of margins between items.
- Use logical properties (`margin-inline`, `padding-block`, `inset-inline-start`) so RTL works without overrides.
- Use `clamp()` for fluid type and spacing: `font-size: clamp(1rem, 0.9rem + 0.5vw, 1.25rem)`.
- Use `rem` for font sizes and spacing and keep the root font size at the browser default.
- Keep specificity low and flat: one class per selector where possible, `:where()` to zero out specificity in base styles.
- Order cascade with `@layer reset, base, components, utilities;` instead of fighting with `!important`.
- Style states with real selectors: `:hover`, `:focus-visible`, `:disabled`, `[aria-expanded="true"]`, `[aria-invalid="true"]`.
- Respect user settings: `@media (prefers-reduced-motion: reduce)` and `@media (prefers-color-scheme: dark)`.
- Pick one naming scheme (BEM, CSS Modules, or Tailwind utilities) per project and follow it.

## Avoid
- `!important` to win a specificity fight. Fix the cascade with `@layer` or lower the competing selector.
- IDs and deep descendant selectors such as `#main .nav ul li a`. Use one class.
- Fixed `height` on text containers. Use `min-height` or let content size the box.
- Magic numbers such as `top: 13px` without a token or comment. Use tokens or explain the value.
- `outline: none` with no replacement. Provide a visible `:focus-visible` style.
- Long `@apply` chains in Tailwind. Extract a component instead.

## Check
- `npx stylelint "**/*.css"` with `selector-max-id: 0` and `declaration-no-important: true` passes.
- Resize from 320 px to 1920 px in devtools with no horizontal scroll and no clipped text.
- Switch `dir="rtl"` on `<html>`; the layout mirrors correctly.
