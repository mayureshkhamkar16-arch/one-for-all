# 21: Every width, from folded phones to 5K ultra-wide

Contract (extends UC-01, launch-blocking): the product looks designed, not stretched, from 280px to 5120px, at 100 to 200 percent zoom, in portrait and landscape. The same quality as on a phone, on any desktop monitor.

## 1. Widths to test
280 (folded phone), 320, 375, 414, 768, 1024, 1280, 1440, 1920, 2560, 2680, 3440 (21:9), 3840 (4K), 5120 (32:9). Also test browser zoom 125, 150 and 200 percent, which changes the CSS width a user sees. Run `python3 scripts/viewport_audit.py <url>` (needs Playwright) and look at the screenshots.

## 2. Layout rules
1. Content lives in a centered container with a cap, for example `mx-auto w-full max-w-[90rem] px-4 sm:px-6 lg:px-10`. Backgrounds, hero media and section bands may be full-bleed; text, forms and cards stay inside the container.
2. Reading measure: body text 45 to 75 characters per line (`max-w-prose` or `max-w-[65ch]`), even when the container is wider.
3. Grids use `repeat(auto-fill, minmax(min(100%, 16rem), 1fr))` or a column count that caps (for example 4 or 6), never "as many columns as fit" without a cap.
4. Fluid type and spacing with `clamp()`, with an upper bound so headlines do not become absurd. Steps for very large screens keep density comparable to phones: for example raise the root size at 2560px and 3840px (`html { font-size: 112.5% }`, then 125%), verify visually, never use unbounded `vw` font sizes.
5. Add large-screen breakpoints. Tailwind v4: `@theme { --breakpoint-3xl: 120rem; --breakpoint-4xl: 160rem; }` then `3xl:` and `4xl:` variants. Tailwind v3: `theme.extend.screens`. Verify against the installed version.
6. Hero and full-height sections use `min-h-svh` with a `max-h` cap so they do not become tall walls on 21:9 screens; keep key content in the visual center.
7. Fixed and sticky elements (nav, chat widgets, cookie banners) align to the container or have max widths; modals and drawers have max widths.
8. Media: `srcset` and `sizes` with sources up to about 2560 to 3840px wide where the layout needs them; AVIF or WebP; vector for logos and icons; avoid upscaled blurry images (the audit warns).
9. Canvas, WebGL and video: cap the device pixel ratio (about 2), cap internal resolution, pause off-screen, reduced-motion fallback.
10. Tiny screens: no horizontal scroll at 280px; wrap long words (`overflow-wrap:anywhere`); stack controls; touch targets at least 44px; inputs 16px or larger.
11. Use container queries for components that appear in sidebars, grids and full pages so they adapt to their slot, not only the viewport.
12. Never rely on a single "desktop" design scaled up: design the 1920, 2560 and 3440 compositions deliberately (whitespace, side rails, multi-column dashboards).

## 3. Gates
G2 includes this matrix. Fail on any horizontal overflow, content stretched edge to edge on 1920px and above, text lines over about 100 characters, or controls under 44px on phones. `ultrawide_lint.py` rules UW-01 to UW-03 catch missing caps and missing large-screen rules statically; `viewport_audit.py` catches them in a real browser.
