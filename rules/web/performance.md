# Web: performance
Load with rules/web.md when the task touches performance.

## Do
- Meet Core Web Vitals at the 75th percentile: LCP at most 2.5 s, INP at most 200 ms, CLS at most 0.1.
- Mark the LCP image `fetchpriority="high"` and never lazy-load it.
- Lazy-load below-the-fold images and iframes with `loading="lazy"`.
- Reserve space for media with `width` and `height` or `aspect-ratio`.
- Serve AVIF or WebP through `<picture>` with responsive `srcset` and `sizes`.
- Self-host WOFF2 fonts, subset them, preload the critical one and set `font-display: swap`.
- Load scripts with `defer` or `type="module"`; load independent third-party scripts with `async`.
- Cache hashed assets with `Cache-Control: public, max-age=31536000, immutable`; serve HTML with `no-cache`.
- Compress text with Brotli.
- Add `<link rel="preconnect">` for origins needed early.
- Break long tasks so input stays responsive (yield with `scheduler.yield()` where supported, otherwise `setTimeout`).
- Animate only `transform` and `opacity`; use `content-visibility: auto` on long offscreen sections.
- Register scroll and touch listeners with `{ passive: true }`.
- Set a JavaScript budget per route and enforce it in CI.

## Avoid
- Interleaving DOM reads and writes (layout thrashing). Batch reads, then writes.
- Lazy-loading the LCP image.
- CSS `@import` chains.
- Large third-party tag bundles loaded on every page.

## Check
- `npx lighthouse https://example.com --only-categories=performance`
- Compare field data from the `web-vitals` library or CrUX against the thresholds.
- Chrome DevTools Performance panel with 4x CPU throttling on the slowest interaction.
