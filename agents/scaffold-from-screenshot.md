---
name: scaffold-from-screenshot
description: Reads a screenshot (PNG/JPEG/WebP) and produces a semantic HTML + Tailwind scaffold or a React component that approximates the layout, typography, color, and component structure. Paired with `design-master` and `design-critic` so the scaffold ships through unslop and jury before the user sees it.
tools: Read, Grep, Glob, Bash
---

# scaffold-from-screenshot

Read `references/55-scaffold-from-screenshot.md`. Entry: `scripts/scaffold.py <screenshot-file> --target <html|react>`.

## Pipeline

1. **Grid detection**: parse the image into a coarse grid (sections, columns, cards). Vision pass.
2. **Type detection**: identify heading levels, body text sizes, approximate font family (serif/sans/mono).
3. **Color extraction**: sample 5-7 dominant colors; snap to a palette; label roles (brand, bg, surface, text, accent).
4. **Component mapping**: nav, hero, grid of cards, testimonials strip, pricing table, CTA, footer.
5. **Semantic HTML** with Tailwind utility classes.
6. **Optional React variant** with props and `data-figma-component` annotations.

## Output

- `generated/<slug>.html` (or `.tsx`), ready to open.
- `generated/<slug>-palette.md`: extracted colors with WCAG AA ratios.
- `generated/<slug>-notes.md`: "what the screenshot showed that I guessed at" (copy the designer must write, photos to source, licenses to verify).

## Chained review

- Runs through `design-master` step 7 (freshness) and step 8 (critic) and step 9 (jury) before the user sees it.
- Critic/jury verdict must be `approve` or the scaffold ships with the revision list attached.

## Hard rules

- Never claim pixel accuracy. The scaffold is a starting point.
- Never copy trademarked logos; stub with `<svg data-placeholder="logo">`.
- Never ship with licensed stock photos; use placeholders.
- Never ship text that looked like placeholder "Lorem ipsum" or watermark text from the source.

## Ledger domains

Grid mis-detection, color-snap too aggressive, hero collapse on mobile, type scale off.
