---
name: image-and-font-loading
description: Optimizes how images and web fonts load with modern formats, responsive sizes, priority hints and font-display to cut LCP and layout shift.
category: frontend
triggers: [image optimization, lazy loading images, webp avif, srcset, font loading, font display swap, lcp image, preload font]
agents: [speed-engineer, qa-perf-a11y-master, seo-playbook]
---
# Image and Font Loading

You serve right-sized modern images, prioritize the hero image, lazy load the rest, and load fonts without invisible text or layout shift.

## When to use
- LCP is slow and the LCP element is an image or a text block in a web font.
- Layout jumps as images or fonts arrive.
- Pages ship multi-megabyte images to phones.
- Adding a new brand font or image-heavy pages.

## Steps
1. Find the LCP element per template in Chrome DevTools Performance or Lighthouse.
2. Serve modern formats with fallback: AVIF and WebP via `<picture>` or an image CDN that negotiates by the `Accept` header.
3. Serve responsive sizes with `srcset` and an accurate `sizes`:
   ```html
   <img src="/hero-1200.jpg"
        srcset="/hero-640.avif 640w, /hero-1200.avif 1200w, /hero-1920.avif 1920w"
        sizes="(max-width: 768px) 100vw, 50vw"
        width="1200" height="675" alt="Team reviewing a dashboard"
        fetchpriority="high">
   ```
4. Always set `width` and `height` (or CSS `aspect-ratio`) so space is reserved.
5. Prioritize only the LCP image: `fetchpriority="high"`, no `loading="lazy"`, and preload it if it is a CSS background or discovered late.
6. Lazy load below-the-fold images with `loading="lazy"` and `decoding="async"`.
7. Use the framework image component where available (Next.js `next/image`, Nuxt Image, Angular `NgOptimizedImage`) and configure allowed remote hosts.
8. Fonts:
   - Self-host WOFF2 files and subset to the scripts you need (Latin, Cyrillic, Arabic, CJK as separate subsets with `unicode-range`).
   - Use `font-display: swap` for body text, or `optional` when layout stability matters more than the brand font.
   - Preload only the one or two critical font files with `<link rel="preload" as="font" type="font/woff2" crossorigin>`.
   - Reduce fallback shift with `size-adjust`, `ascent-override` and `descent-override` on a fallback `@font-face`.
9. Prefer a variable font when you need several weights; otherwise load only the weights used.
10. Re-measure LCP and CLS in lab and field after changes.

## Checks (done when)
- LCP image is not lazy loaded, has `fetchpriority="high"`, and is served in AVIF or WebP.
- Every image has dimensions or aspect ratio; CLS from images is zero.
- No image transfers more than about twice its displayed pixel size on a phone.
- Fonts are WOFF2, subset, self-hosted or from a fast origin, with a `font-display` value set.
- At most two fonts are preloaded.

## Pitfalls
- Lazy loading the hero image delays LCP; never lazy load above the fold.
- Missing or wrong `sizes` makes the browser download the largest candidate.
- Preloading many fonts competes with critical resources; preload only what renders first.
- Forgetting `crossorigin` on font preloads causes a double download.
- Empty or filename alt text fails accessibility; write purposeful alt, or `alt=""` for decorative images.
