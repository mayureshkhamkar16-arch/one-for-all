# Rules: CSS / HTML (Tailwind-first, responsive)

Load when the task touches CSS / HTML. Apply on top of the field skill, never instead of it.

- Mobile-first; fluid from ~320px to ultrawide. Test real breakpoints, not just one.
- Prefer flex/grid and logical properties; avoid fixed heights that clip content. `clamp()` for fluid type/space.
- Animate only `transform`/`opacity`; honour `@media (prefers-reduced-motion: reduce)`.
- Semantic HTML first (`button`, `nav`, `main`, `label`); ARIA only to fill gaps. Visible focus states.
- Colour contrast >= WCAG AA (4.5:1 text). Touch targets >= 44px. `alt` on meaningful images.
- Tailwind: design tokens via config, no magic inline styles; extract repeated utility clusters into components, not `@apply` soup.
