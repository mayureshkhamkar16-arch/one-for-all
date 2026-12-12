# Web: patterns
Load with rules/web.md when the task touches patterns.

## Do
- Structure pages with landmarks and a logical heading outline.
- Use `<button>` for actions, `<a href>` for navigation, `<label for>` for every input.
- Use native widgets: `<dialog>` with `showModal()`, `<details>` and `<summary>`, the `popover` attribute, `<input type="date">`.
- Add ARIA only when no native element fits, and keep states (`aria-expanded`, `aria-current`) in sync.
- Organise CSS with `@layer reset, base, components, utilities;`.
- Keep design tokens in custom properties on `:root`.
- Lay out pages with Grid and components with Flexbox; make components respond to their container with `@container`.
- Scale type fluidly with `clamp()` and `rem`.
- Use logical properties (`margin-inline`, `padding-block`) for writing-mode support.
- Write media queries mobile first and add `prefers-reduced-motion` alternatives for animation.
- Delegate events from a stable parent instead of binding listeners per item.
- Wrap reusable framework-free widgets as custom elements with `customElements.define`.

## Avoid
- Clickable `div` and `span` elements. Use `button` or `a`.
- `!important` to win specificity fights. Use layers.
- `outline: none` without a visible replacement focus style.
- Positive `tabindex` values.
- Fixed `px` font sizes that ignore user settings.

## Check
- `npx html-validate "dist/**/*.html"`
- `npx stylelint "**/*.css"`
- `npx @axe-core/cli https://localhost:8080`
