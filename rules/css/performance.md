# CSS: performance
Load with rules/css.md when the task touches performance.

## Do
- Inline critical above-the-fold CSS (under about 14 KB compressed) and load the rest with a normal `<link rel="stylesheet">`.
- Remove unused CSS at build time: Tailwind content scanning, or PurgeCSS for other stacks.
- Minify and compress CSS (Lightning CSS or cssnano, then Brotli or gzip at the server).
- Animate only `transform` and `opacity`; they run on the compositor without layout or paint.
- Use `will-change` only on elements about to animate, and remove it afterwards.
- Use `content-visibility: auto` with `contain-intrinsic-size` on long off-screen sections.
- Use `contain: layout paint` on isolated widgets so their changes do not trigger page-wide layout.
- Set `width` and `height` attributes or `aspect-ratio` on images and embeds to prevent layout shift (CLS under 0.1).
- Load fonts with `font-display: swap`, preload the one or two critical WOFF2 files, and subset them.
- Limit web font weights and families; prefer a variable font over many static files.
- Keep selectors simple; avoid universal selectors in compound rules such as `.list *`.
- Lazy load below-the-fold background images by setting them from a class added when the section is visible.

## Avoid
- Animating `top`, `left`, `width`, `height` or `box-shadow` on large areas. Use `transform` and a pseudo-element for shadows.
- `@import` inside CSS files at runtime. It serializes downloads; bundle instead.
- Huge `box-shadow`, `filter: blur()` or `backdrop-filter` on scrolling content. They are expensive to repaint.
- Reading layout (`offsetHeight`) and writing styles in the same loop in JS. Batch reads, then writes.
- Shipping a whole icon font for five icons. Use inline SVG or an SVG sprite.

## Check
- `npx lighthouse <url> --only-categories=performance` shows no "Eliminate render-blocking resources" or "Reduce unused CSS" findings on changed pages.
- Chrome DevTools Performance panel shows no long "Recalculate Style" or "Layout" tasks over 50 ms during interaction.
- The Coverage tab reports under 50 percent unused CSS on the main route.
