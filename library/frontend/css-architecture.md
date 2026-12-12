---
name: css-architecture
description: Organizes CSS for large apps with layers, tokens, scoping and modern features so styles stay predictable and specificity wars disappear.
category: frontend
triggers: [css architecture, css layers, specificity, css modules, container queries, css organization, global css cleanup]
agents: [design-master, deep-modules, code-review-jury]
---
# CSS Architecture for Large Apps

You get a stylesheet structure with explicit cascade layers, token-driven values, scoped component styles, and lint rules that keep it that way.

## When to use
- Styles override each other unpredictably and `!important` keeps spreading.
- Global CSS is large and nobody dares delete anything.
- Choosing between CSS modules, utility classes, or CSS-in-JS.
- Making components responsive to their container, not the viewport.

## Steps
1. Declare cascade layers once, in order, at the top of the entry stylesheet:
   ```css
   @layer reset, vendor, tokens, base, components, utilities, overrides;
   ```
   Third-party CSS goes into the `vendor` layer via `@import url("vendor.css") layer(vendor);`, which must come before any other rules except `@layer` statements.
2. Put design tokens in `:root` as custom properties in the `tokens` layer; components use only `var(--token)` values.
3. Scope component styles with CSS modules, framework scoped styles, or `@scope` where supported, so class names do not collide.
4. Keep selectors flat: one class per rule where possible; avoid IDs and deep descendant chains. Use native nesting sparingly, no deeper than two levels.
5. Use modern layout: grid and flex with `gap`, logical properties (`margin-inline`, `padding-block`) for RTL support, and `clamp()` for fluid type and spacing.
6. Make components responsive to their container with container queries:
   ```css
   .card-wrap { container-type: inline-size; }
   @container (min-width: 32rem) { .card { grid-template-columns: 1fr 2fr; } }
   ```
7. Use `:where()` for zero-specificity defaults and `:is()` to group selectors.
8. Lint with Stylelint (a standard config plus rules for max specificity, no `!important` outside `overrides`, and allowed units).
9. Find dead CSS with coverage in Chrome DevTools across key pages, then delete in small, reviewed batches with visual regression checks.
10. Document the layer order and naming rules in a short `STYLES.md` next to the entry stylesheet.

## Checks (done when)
- Layer order is declared in one place and every stylesheet belongs to a layer.
- `!important` appears only in the `overrides` or `utilities` layer.
- Component styles reference tokens, with no raw hex colors outside the tokens layer.
- Stylelint runs in CI with zero errors.
- Visual regression tests pass after dead CSS removal.

## Pitfalls
- Unlayered styles beat all layered styles; forgetting to layer legacy CSS flips the cascade unexpectedly.
- Deep nesting recreates specificity problems that layers were meant to solve.
- Physical properties (`margin-left`) break right-to-left layouts; use logical ones.
- Media queries for components placed in different containers fail; use container queries.
- Deleting CSS by guess without coverage and visual tests breaks rarely visited pages.
