# 06: Motion, 3D, Effects & SFX Playbook

Deep library facts: domains/lenisap-bits.md (GSAP, ScrollTrigger, SplitText, Lenis, React Bits), domains/design.md (R3F/Three, Motion/Framer, Reanimated, Lottie/Rive, native CSS, timing logic), domains/motion-design-pro.md (+ motion-design-pro-refs/) for rendered video/reels. This file decides WHAT to use WHEN, and the guard rails that keep it fast and accessible.

## 1. Motion budget by project type (choose a level, write it in the PNS brief)
| Level | Description | Typical projects | Tech |
|---|---|---|---|
| 0 Utility | state feedback only (focus, hover, toasts), <= 200ms | admin, forms, B2B portals | CSS transitions |
| 1 Refined | ordered entrance reveals, hover polish, smooth scroll | brochure, local business, content | CSS + small GSAP/Motion, optional Lenis |
| 2 Expressive | scroll storytelling, text splits, magnetic/cursor, page transitions | D2C store landing, startup, portfolio | GSAP + ScrollTrigger + Lenis, View Transitions |
| 3 Showpiece | pinned scenes, horizontal sections, shader/3D accents | agency, launches, campaign | + R3F/Three/GLSL, preloader |
| 4 Immersive | full 3D/interactive world, sound | experiments, awards-style | R3F, post-processing, audio, strict perf budget |
Transactional pages (cart, checkout, forms) stay at Level 0-1 even on a Level 3 site. Showpiece effects go on landing/story pages only.

## 2. Motion language (define once per project; reuse everywhere)
| Token | Value (starting point) | Use |
|---|---|---|
| `--dur-fast` | 120-180ms | hover, press, toggles |
| `--dur-base` | 240-360ms | menus, modals, tabs |
| `--dur-slow` | 600-1000ms | reveals, section transitions |
| `--dur-cinematic` | 1.2-2s | hero intros, scene changes (rare) |
| `--ease-out` | cubic-bezier(.22,1,.36,1) (expo-ish out) | entrances (default) |
| `--ease-in-out` | cubic-bezier(.65,0,.35,1) | moves between states |
| `--ease-spring` | spring/overshoot (GSAP `back.out(1.4)`, Motion spring) | playful/GenZ only |
Rules: exits shorter than entrances (~60-70%); stagger 40-90ms per item, cap total stagger ~600ms; one primary easing family per brand (personality from 04-S3); never animate layout properties (width/height/top/left) - use transform/opacity (FLIP for layout changes); keep distance small for text (12-32px), larger for decorative media; consistent direction logic (content enters from below, overlays from their origin).

## 3. Recipes (minimal, production-safe; adapt, don't paste blindly)
### 3.1 Lenis + GSAP wiring (smooth scroll, one RAF loop)
```js
import Lenis from "lenis"; import gsap from "gsap"; import { ScrollTrigger } from "gsap/ScrollTrigger";
gsap.registerPlugin(ScrollTrigger);
const lenis = new Lenis({ lerp: 0.1 });            // skip entirely when reduced motion
lenis.on("scroll", ScrollTrigger.update);
gsap.ticker.add((t) => lenis.raf(t * 1000));
gsap.ticker.lagSmoothing(0);
```
Skip Lenis when `prefers-reduced-motion: reduce`, on touch if it hurts feel, and for pages that are mostly forms/apps. Keep anchor links, keyboard scrolling and find-in-page working (test it).

### 3.2 Reduced-motion + responsive gating (GSAP)
```js
const mm = gsap.matchMedia();
mm.add({ ok: "(prefers-reduced-motion: no-preference)", fine: "(hover: hover) and (pointer: fine)" }, (ctx) => {
  const { ok, fine } = ctx.conditions; if (!ok) return;      // static, fully usable fallback
  // build timelines here; use `fine` for hover-only effects
  return () => {};                                          // matchMedia auto-reverts on change/unmount
});
```
### 3.3 Staggered scroll reveal (no per-element triggers)
```js
gsap.set(".reveal", { autoAlpha: 0, y: 24 });
ScrollTrigger.batch(".reveal", { start: "top 85%", once: true,
  onEnter: (els) => gsap.to(els, { autoAlpha: 1, y: 0, duration: .8, ease: "power3.out", stagger: .08 }) });
```
Content must be visible without JS: set the hidden initial state with JS (or a `.js` class), not CSS-only.
### 3.4 Magnetic hover (fine pointers only)
```js
const xTo = gsap.quickTo(el, "x", { duration: .4, ease: "power3" }), yTo = gsap.quickTo(el, "y", { duration: .4, ease: "power3" });
el.addEventListener("pointermove", (e) => { const r = el.getBoundingClientRect();
  xTo((e.clientX - (r.left + r.width / 2)) * .3); yTo((e.clientY - (r.top + r.height / 2)) * .3); });
el.addEventListener("pointerleave", () => { xTo(0); yTo(0); });
```
### 3.5 Parallax and depth
Use `scrub` with small ranges (-10%..10%) on images inside overflow-hidden wrappers; never parallax body text; layer speeds differ by 0.1-0.3; disable under reduced motion and on low-power devices. Native alternative: CSS scroll-driven animations (`animation-timeline: view()`, `animation-range`) - check support, keep an IntersectionObserver fallback.
### 3.6 Text effects
SplitText (lines/words/chars) for headline reveals: split by lines for readability, mask each line (overflow hidden) and slide up; re-split on resize/fonts loaded (`document.fonts.ready`); keep real text in DOM (a11y: use `aria-label` on the container or keep split spans `aria-hidden` with the full text available). Scramble/typewriter only for short labels.
### 3.7 Pinned storytelling / horizontal scroll
Pin one section, scrub a single timeline; keep total pinned distance reasonable (<= ~3-4 viewport heights), provide visible progress, `anticipatePin`, `invalidateOnRefresh`, and a simple stacked layout on small screens/reduced motion.
### 3.8 Page transitions
Progressive enhancement: `document.startViewTransition(...)` (SPA) or cross-document `@view-transition { navigation: auto; }` with named transitions on shared elements; fall back to instant navigation. Keep < 500ms. In Next/React, use the framework's supported pattern; verify current docs.
### 3.9 Cursor and interaction layers
Custom cursor only as an addition (never hide the native cursor on forms/links); fine pointer only; follow with quickTo; states for link/drag/media; keep contrast; no cursor effects on touch.
### 3.10 Numbers, marquees, loaders
Count-up once on first view with `Intl.NumberFormat`; marquee as texture, pause on hover and reduced motion; preloader only if assets truly need it (<= 1.2s, skip on repeat visit, never blocks LCP content for crawlers).
### 3.11 Hover/transition polish for e-commerce
Image swap on hover (second photo), quick-add slide-up, wishlist heart micro-burst, add-to-cart fly-to-cart (transform only), price change tick, skeleton shimmer. 120-250ms, no layout shift.

## 4. 3D & shaders
**When:** product showcase, brand world, hero accent, data-viz moments. **When not:** every site; content-first pages; low-end audiences; when a looping video or image sequence does the job.
**Stack:** React Three Fiber + drei (React 18/19 version pairing matters), or vanilla Three.js; Spline/Rive/Lottie for designer-authored assets; GLSL for custom shaders (gradients, noise, distortion, grain).
**Assets:** glTF/GLB, Draco or Meshopt compression, KTX2/Basis textures, < ~2-5 MB model on mobile, bake lighting where possible, compress HDRI; lazy-load the Canvas after LCP content.
**Performance rules:** clamp DPR (`dpr={[1, 1.75]}`), `frameloop="demand"` when static, pause when offscreen/tab hidden, instancing for repeats, limit lights/shadows/post-processing, dispose geometries/materials/textures on unmount, `PerformanceMonitor`/adaptive quality, test on a real mid-range Android.
**Fallbacks:** detect WebGL; show poster/video/static render if unsupported, `saveData`, low memory, or reduced motion. Never let 3D block navigation or forms.
**Interaction:** map scroll to camera/rotation via GSAP timeline or drei ScrollControls; hover/tilt with spring damping; keep gestures discoverable; keyboard alternative to drag-only controls.
**Shaders/effects ideas:** noise gradient backgrounds, liquid hover distortion, grain overlay, ripple on click, particle fields (instanced points), displacement image reveals. Cap resolution, avoid per-frame allocations, cheap at 60fps.

## 5. SFX & audio (opt-in, tasteful)
- Default OFF/muted; offer a visible toggle (remember preference); never autoplay; start audio only after a user gesture (browser policy: resume `AudioContext`); respect reduced-motion/"reduce data" as hints to stay silent.
- Use short sounds (< 1.5s, ~10-60 KB each; Opus/AAC/MP3), preloaded lazily after first interaction, pooled, normalized, quiet (peak around -12 dBFS, no harsh highs). Libraries: Howler.js or plain Web Audio; or synthesize tiny UI sounds with Web Audio oscillators (no licensing risk).
- Sound map: hover tick (very subtle), click/tap pop, add-to-cart soft chime, success rising pair, error low soft thud, page transition whoosh, ambient loop (opt-in only, fade in/out).
- Licensing: only own/CC0/purchased with license log. Subtitle/visual equivalent for any meaning-bearing sound.
- Gen Alpha/gamified projects: richer feedback is expected; still muted by default with a clear speaker control.

## 6. Video & reels (rendered outputs)
Use domains/motion-design-pro.md: Remotion (React) -> MP4, vertical 9:16 reels, 16:9, kinetic type, logo stings, data animations; FFmpeg export presets; reference-matching workflow. For website hero videos: encode H.264/H.265/AV1 + WebM, <= ~1-2 MB loop on mobile, poster image, `muted playsinline`, `preload="none"|"metadata"`, pause offscreen.

## 7. Performance + accessibility guard rails for ALL motion
1. Animate only `transform`, `opacity` (and `filter` sparingly); promote layers deliberately (`will-change` only during animation).
2. Frame budget 16ms: no layout reads/writes interleaved; batch DOM reads; use `ScrollTrigger.batch`, `quickTo`, `requestAnimationFrame`, passive listeners.
3. Cleanup: kill ScrollTriggers/tweens/listeners on unmount (`useGSAP`/`gsap.context`), disconnect observers, cancel RAF; call `ScrollTrigger.refresh()` after images/fonts/layout settle.
4. Gate by capability: `prefers-reduced-motion`, `(hover: hover)`, `navigator.connection?.saveData`, `deviceMemory`/`hardwareConcurrency` heuristics, viewport size; degrade (fewer layers, no 3D, static image) instead of failing.
5. Pause when offscreen (IntersectionObserver) and when the tab is hidden.
6. Budgets: initial animation JS aim <= ~60-80 KB gz beyond core; total JS per 01c; keep INP <= 200ms after interaction effects; LCP element never animated in from opacity 0 late.
7. No scroll-jacking that breaks native feel; never trap keyboard/focus; no flashing > 3/sec; provide pause/stop for auto-moving content > 5s.
8. Test: Chrome Performance panel (long tasks, layout shifts), Lighthouse, real-device recording, slow-motion review, reduced-motion toggle, tab-away/back.

## 8. Anti-patterns
Same fade-up on everything · 3s+ intros · preloader hiding SEO-critical content · hijacking scroll speed · parallax text · gratuitous 3D with no purpose · heavy blur layers stacked · hover-only essential UI · animation that delays the CTA · motion that conflicts with brand tone (playful springs on a customs-compliance page).

## 9. Library choice cheat-sheet
Simple state/hover -> CSS. Component enter/exit in React -> Motion (Framer). Scroll/timeline/text/pinning -> GSAP (+ScrollTrigger, SplitText free) with Lenis for smooth scroll. Ready-made animated components -> React Bits (copy-in, verify license/perf). Designer-authored vector animation -> Lottie (small, linear) or Rive (interactive state machines). 3D -> R3F/Three. Shader backgrounds -> small custom GLSL or a lightweight lib. Mobile native -> Reanimated. Video output -> Remotion. Decision matrix: domains/design.md Part 9.

## 10. Jank/debug playbook
Symptom -> likely cause -> fix: stutter on scroll -> animating layout/paint-heavy props or too many ScrollTriggers -> transform/opacity, batch, `will-change`, reduce blur; jump at pin start -> layout shift/fonts/images -> set sizes, refresh after load; double scroll feel -> two scroll systems -> one Lenis, drop CSS `scroll-behavior: smooth`; memory growth -> missing dispose/cleanup; mobile heat -> DPR/post-processing/particles too high; text flicker after split -> fonts not ready -> split after `document.fonts.ready`; hydration warnings -> animation initial state set during SSR -> set in effect.
