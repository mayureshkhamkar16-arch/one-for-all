# Rules: Web platform (HTML, CSS, browser APIs)

Load when the task touches plain web pages, HTML, CSS or browser APIs without a framework. Apply on top of the field skill, never instead of it.

- Valid, semantic HTML5: landmarks (`header`, `nav`, `main`, `footer`), one `h1`, headings in order, `button` for actions, `a` for navigation.
- Native elements first: `<dialog>`, `<details>`, the `popover` attribute, typed inputs and built-in form validation.
- Accessibility to WCAG 2.2 AA: labelled controls, visible `:focus-visible` styles, 4.5 to 1 text contrast, full keyboard operation.
- CSS with custom properties for tokens, cascade layers for order, logical properties, and `rem` for type.
- Mobile first; respect `prefers-reduced-motion` and `prefers-color-scheme`.
- Progressive enhancement: core content and forms work before JavaScript loads.
- JavaScript as ES modules (`<script type="module">`); no inline event handler attributes.
- Images with `width`, `height`, `alt`, `srcset` and `sizes`.
- Security headers on every response: CSP, HSTS, `X-Content-Type-Options: nosniff`.
- Check with `html-validate`, `stylelint`, axe and Lighthouse in CI.
