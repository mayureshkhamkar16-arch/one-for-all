---
name: lenisap-bits
description: "Complete reference for the GSAP + Lenis + React Bits animation stack GSAP core/timeline/ScrollTrigger/SplitText/plugins, Lenis smooth-scroll engine, and React Bits free component library. Use for any scroll animation, motion design, parallax, pinning, text reveal, or GenZ-style interactive UI work."
---

# LenisAP Bits: GSAP + Lenis + React Bits Reference

Three libraries, one stack. This is the standard combo for the scroll-driven,
motion-heavy GenZ aesthetic (stagger reveals, magnetic hovers, parallax,
glassmorphism) this project targets.

**Which does what:**
| Layer | Library | Job |
|---|---|---|
| Scroll physics | **Lenis** | Makes native scroll silky, syncs to 60/120fps raf loop |
| Animation engine | **GSAP** | Actually moves things - tweens, timelines, text splits, scroll-triggering |
| Ready-made components | **React Bits** | Pre-built animated pieces (text reveals, backgrounds, cards) you drop in and wire to the above |

GSAP (incl. its plugins) is **free for commercial use under the GSAP Standard License** (not MIT; see gsap.com/community/standard-license). Lenis is MIT. React Bits is MIT + Commons Clause. No paid tier is required for anything in this file. (Superseded by the standalone skill `lenisap-bits`, verified 2026-10-24.)

---

## PART 1: GSAP (GreenSock Animation Platform)

Source: https://github.com/greensock/GSAP · Docs: https://gsap.com/docs/v3/
License note: as of **April 30, 2025**, GSAP is 100% free for everyone, including
every plugin that used to require a paid "Club GreenSock" membership (ScrollTrigger,
SplitText, MorphSVG, DrawSVG, ScrollSmoother, Inertia, Physics2D, CustomEase, etc.)
and including commercial/client work. This followed Webflow's October 2024
acquisition of GreenSock. There is no more "GSAP Pro" - one free package, everything
included. Old references to buying a Club GreenSock membership are obsolete.

### Install

```bash
npm install gsap
```
CDN:
```html
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15/dist/gsap.min.js"></script>
```
Plugins are imported from the same `gsap` package (no separate install):
```js
import gsap from 'gsap'
import { ScrollTrigger } from 'gsap/ScrollTrigger'
import { SplitText } from 'gsap/SplitText'
import { useGSAP } from '@gsap/react' // separate package, see React section

gsap.registerPlugin(ScrollTrigger, SplitText)
```

### Core API: tweens

```js
gsap.to(targets, vars)       // animate FROM current state TO vars - most common
gsap.from(targets, vars)     // animate FROM vars TO current state - good for entrances
gsap.fromTo(targets, fromVars, toVars) // explicit start + end, no reading current state
gsap.set(targets, vars)      // apply instantly, duration 0
```

- `targets`: CSS selector string, DOM element, array, or NodeList
- Always use **camelCase** properties in `vars`: `backgroundColor`, `marginTop`, `rotationX`, `scaleY`
- Prefer animating **transform-friendly** properties (`x`, `y`, `scale`, `rotation`, `opacity`)
  over layout properties (`width`, `height`, `top`, `left`) - transforms stay on the
  GPU compositor thread and don't trigger reflow. This matches the project's own
  performance standards.

### Easing

Format: `<type>.<direction>` - direction is `.in` (slow start), `.out` (slow end,
most natural for UI), or `.inOut` (slow both ends).

```js
ease: "power1.out"          // default GSAP feel
ease: "power2.inOut"
ease: "power3.inOut"        // smooth, common choice
ease: "back.out(1.7)"       // overshoot then settle - the number controls overshoot amount
ease: "elastic.out(1, 0.3)" // springy bounce
ease: "expo.out"            // fast start, hard decelerate - dramatic
ease: "none"                // linear - REQUIRED for scrub-tied ScrollTrigger tweens
```
Set global/timeline defaults instead of repeating ease on every tween:
```js
gsap.defaults({ ease: "power2.out", duration: 1 })
gsap.timeline({ defaults: { ease: "power2.out" } })
```
`"slow"`, `"rough"`, `"expoScale"` ship in a separate EasePack file (not core).
`CustomEase`, `CustomBounce`, `CustomWiggle` are separate plugin imports too, but
still free.

### Stagger

```js
stagger: 0.1                                    // 0.1s offset between each target
stagger: { amount: 0.3, from: "center" }         // total 0.3s spread, starts from center
stagger: { each: 0.1, from: "random" }           // 0.1s each, random order
// from options: "start" | "end" | "center" | "edges" | "random" | (index number)
```

### Timelines (sequencing)

```js
const tl = gsap.timeline({ defaults: { ease: "power2.out", duration: 0.6 } })
tl.to(".a", { x: 100 })
  .to(".b", { y: 50 }, "-=0.3")   // position parameter: start 0.3s before previous ends
  .to(".c", { opacity: 1 }, "<")  // "<" = same start time as previous animation
  .addLabel("mid")
  .to(".d", { scale: 1.2 }, "mid")
```
Position parameter cheatsheet: `"+=1"` (1s after previous ends), `"-=0.5"` (overlap),
`"<"` (start with previous), `">"` (start when previous ends, default), a label name,
or an absolute time in seconds.

Nesting timelines:
```js
const master = gsap.timeline()
const child = gsap.timeline()
child.to(".a", { x: 100 }).to(".b", { y: 50 })
master.add(child, 0)
```
Playback controls: `tl.play()`, `.pause()`, `.reverse()`, `.restart()`, `.time(2)`,
`.progress(0.5)`, `.kill()`, `.timeScale(2)` (2x speed).

### Performance helper: `quickTo` (for continuous input like mouse-follow / magnetic hover)

```js
let xTo = gsap.quickTo("#cursor", "x", { duration: 0.4, ease: "power3" })
let yTo = gsap.quickTo("#cursor", "y", { duration: 0.4, ease: "power3" })
container.addEventListener("mousemove", (e) => {
  xTo(e.pageX)
  yTo(e.pageY)
})
```
Far cheaper than calling `gsap.to()` on every mousemove - this is the correct
pattern for magnetic hover / cursor-follow effects in the project's design system.

---

## PART 2: GSAP ScrollTrigger

Scroll-linked animation. Free since April 2025 (previously Club-only).

### Basic trigger (fires once on enter)

```js
gsap.to(".box", {
  x: 500,
  scrollTrigger: ".box" // shorthand: animate once when .box enters viewport
})
```

### Full config

```js
gsap.to(".box", {
  x: 500,
  scrollTrigger: {
    trigger: ".box",       // element that triggers the animation
    start: "top center",   // "<trigger position> <scroller position>"
    end: "bottom center",  // same syntax; or "+=500" (px past start)
    scrub: true,           // tie animation progress directly to scroll position
    pin: true,             // pin the trigger element while active
    markers: true,         // caution DEV ONLY - draws visual debug markers, remove for prod
    toggleActions: "play none none reset" // onEnter onLeave onEnterBack onLeaveBack
  }
})
```

- `scrub: true` - animation exactly tracks scrollbar position (can feel jerky)
- `scrub: 1` (or any number) - same, but with N seconds of catch-up smoothing (preferred, feels better)
- `scrub` tweens **must** use `ease: "none"` - GSAP throws away custom easing when scrubbing since scroll position IS the timing driver
- `pin: true` pins the `trigger` element; use `pin: ".other-element"` to pin something else
- `end: "+=1500"` - pin/animate for 1500px of additional scroll (common pattern for pin duration)
- Always add `markers: true` while building, strip it before shipping

### Standalone `ScrollTrigger.create()`

```js
ScrollTrigger.create({
  trigger: sectionRef.current,
  start: "top 120%",
  onEnter: () => { /* run anything, not just animation */ },
  onLeave: () => {},
  onEnterBack: () => {},
  onLeaveBack: () => {}
})
```
Useful for triggering non-GSAP side effects (state changes, class toggles) off scroll
position without needing a tween.

### Horizontal scroll section (pinned wrapper + horizontal tween)

```js
const scrollTween = gsap.to(scrollingEl, {
  xPercent: () => -Math.max(0, scrollingEl.scrollWidth - window.innerWidth),
  ease: "none",
  scrollTrigger: {
    trigger: scrollingEl,
    pin: scrollingEl.parentNode, // pin the WRAPPER, not the moving element
    start: "top top",
    end: "+=1000"
  }
})
```
Nested triggers inside a horizontal-scroll section must reference `containerAnimation`
so their start/end positions resolve against horizontal movement, not vertical:
```js
gsap.to(".nested-el", {
  y: 100,
  scrollTrigger: {
    containerAnimation: scrollTween, // REQUIRED for correctness inside horizontal scroll
    trigger: ".nested-wrapper",
    start: "left center",
    toggleActions: "play none none reset"
  }
})
```

### Operational rules (avoid the most common bugs)

- Call `ScrollTrigger.refresh()` after: window resize, dynamic content changes, or
  images/fonts finishing load - start/end positions don't auto-recalculate for these.
- `ScrollTrigger.update()` must be called manually inside any custom raf loop that
  isn't GSAP's own ticker (this is exactly why the Lenis↔GSAP sync in Part 3 matters).
- Pinning uses `position: fixed` under the hood, not transforms - this is intentional;
  GSAP found `position: fixed` renders more consistently across browsers for scroll
  than transform-based pinning despite transforms usually being preferred elsewhere.
- ScrollTrigger does NOT use `IntersectionObserver` internally (lacks needed
  functionality/compat) - you can still use both together if needed for other logic.

---

## PART 3: GSAP SplitText (text reveal animations)

Free since GSAP 3.13 (mid-2024). Major rewrite in 3.13 - ~7kb, 14 new features
(masking, responsive re-split, accessibility, nested-element slicing).

### Basic usage

```js
import { SplitText } from 'gsap/SplitText'
gsap.registerPlugin(SplitText)

const split = SplitText.create("#headline", { type: "chars" })
gsap.from(split.chars, {
  opacity: 0, y: 20, stagger: 0.05, duration: 0.6, ease: "back.out"
})
```
`SplitText.create()` is the recommended 3.13+ syntax; `new SplitText()` still works
identically.

### Split types

```js
type: "chars"              // per-character - dramatic, expensive on long text, harder for a11y
type: "words"              // per-word - natural for staggered reveals
type: "lines"              // per-line - smoothest for hero headings, each line as a unit
type: "chars, words"       // combine - animate chars without breaking word wrapping
```
Rule of thumb: pick the **smallest unit that achieves the effect** - fewer split
elements = smoother performance, matching the project's perf-first standard.

### Masking (cinematic reveal: wraps split units in overflow:hidden)

```js
SplitText.create("#target", { type: "words", mask: "words" })
```
`mask` value must match ONE of `"lines"`, `"words"`, or `"chars"` - can't mask
multiple split types at once. This replaces the old manual pattern of hand-wrapping
text in `overflow: hidden` parent divs.

### Responsive re-split (v3.13+, handles resize/font-load correctly)

```js
SplitText.create(".split", {
  type: "lines, words",
  mask: "lines",
  autoSplit: true,           // auto re-splits on resize/font load
  onSplit(self) {             // re-fires after every re-split - put animation logic HERE
    return gsap.from(self.words, {
      duration: 1, y: 100, autoAlpha: 0, stagger: 0.05
    })
  }
})
```
Without `autoSplit`/`onSplit`, line splits are cached against render width at split
time - resize breaks the line boundaries (wrappers stay, text reflows wrong). For
`chars`/`words`-only splits this is usually a non-issue since they don't depend on
layout; only `lines` needs this.

### Accessibility (built in, but verify)

SplitText auto-adds `aria-label` to the original element and `aria-hidden` to the
generated char/word/line spans. Confirm this lands correctly - don't skip
accessibility review here per project standards.

---

## PART 4: GSAP + React (`useGSAP` hook)

Package: `@gsap/react` - official, separate install.

```bash
npm install @gsap/react
```

```jsx
import { useRef } from 'react'
import gsap from 'gsap'
import { useGSAP } from '@gsap/react'

function Component() {
  const container = useRef()

  useGSAP(() => {
    // selectors are scoped to `scope` below - safe, no leaking to other components
    gsap.to(".box", { rotation: "+=360", duration: 3 })
  }, { scope: container }) // dependency array also works: useGSAP(fn, [dep])

  return <div ref={container} className="container">...</div>
}
```

### Why `useGSAP` over raw `useEffect`

- Wraps `gsap.context()` under the hood - auto-reverts (kills) every tween/timeline/
  ScrollTrigger/SplitText/Draggable instance created inside it on unmount. No manual
  cleanup code needed.
- Correctly handles **React 18 StrictMode's double-invoke** in dev - raw `useEffect`
  GSAP code will visibly double-fire animations in StrictMode; `useGSAP` won't.
- SSR-safe for Next.js - implements `useIsomorphicLayoutEffect` (prefers
  `useLayoutEffect`, falls back to `useEffect` if `window` undefined). Still needs
  `"use client"` at the top of the file if using the app router.
- `scope` option: pass a container ref so CSS-selector targets (`".box"`) only match
  inside that ref, not the whole document - prevents cross-component collisions.
- Second arg accepts either a dependency array (React-`useEffect`-style) or a config
  object: `{ dependencies: [x], scope: container, revertOnUpdate: true }`.
- `contextSafe()` - wrap event handlers that create tweens *outside* the initial
  `useGSAP` callback (e.g. an onClick handler) so they're still tracked and reverted
  correctly:
```js
const { contextSafe } = useGSAP({ scope: container })
const onClick = contextSafe(() => {
  gsap.to(".box", { rotation: "+=360" })
})
```

### ScrollTrigger in React: cleanup discipline

`useGSAP` handles unmount cleanup automatically, but be deliberate in SPA route
changes - a ScrollTrigger from a previous route can leak listeners if the component
tree doesn't actually unmount (e.g. persistent layouts). Prefer scoping every
ScrollTrigger inside a `useGSAP({ scope: ... })` call per page/section component
rather than one global setup file.

---

## PART 5: Other free GSAP plugins (all included, zero extra cost)

| Plugin | What it does |
|---|---|
| `ScrollToPlugin` | Programmatic smooth-scroll-to-position (GSAP's own version - Lenis's `scrollTo()` usually preferred when Lenis is active, see Part 6) |
| `ScrollSmoother` | GSAP's own smooth-scroll wrapper - **redundant with Lenis**; pick one, not both (this project standardizes on Lenis) |
| `Flip` | FLIP-technique layout transitions - animate an element smoothly between two different DOM states/positions |
| `Draggable` | Drag interactions, with inertia |
| `Observer` | Normalized wheel/touch/pointer event detection across browsers/devices |
| `MotionPathPlugin` | Animate along an SVG path |
| `MorphSVGPlugin` | Morph between SVG shapes |
| `DrawSVGPlugin` | Animate SVG stroke drawing |
| `ScrambleTextPlugin` | Scramble/decode-in text effect |
| `CustomEase` / `CustomBounce` / `CustomWiggle` | Author custom easing curves |
| `Physics2DPlugin`, `InertiaPlugin` | Physics-based motion |

All registered the same way: `gsap.registerPlugin(PluginName)` after importing from
`gsap/PluginName`.

### `gsap.utils` (bundled in core, no import needed beyond `gsap`)

`gsap.utils.clamp()`, `.mapRange()`, `.normalize()`, `.interpolate()`, `.random()`,
`.snap()`, `.toArray()`, `.selector()`, `.wrap()`, `.pipe()` - general-purpose math/
array helpers, useful inside custom animation logic (e.g. `wrap()` for cycling
through a color array across staggered elements).

---

## PART 6: LENIS (Smooth Scroll Engine)

Source: https://github.com/darkroomengineering/lenis · License: MIT · Bundle: <4kb
Maintainer: darkroom.engineering

### Install

```bash
npm i lenis
```
```js
import Lenis from 'lenis'
```
CDN:
```html
<script src="https://unpkg.com/lenis@1.3.27/dist/lenis.min.js"></script>
```

### Basic setup

```js
const lenis = new Lenis({ autoRaf: true })
lenis.on('scroll', (e) => console.log(e))
```

### Manual raf loop (use when NOT syncing to GSAP's ticker)

```js
const lenis = new Lenis()
function raf(time) {
  lenis.raf(time)
  requestAnimationFrame(raf)
}
requestAnimationFrame(raf)
```

### Recommended CSS (required for `autoToggle`, general correctness)

```js
import 'lenis/dist/lenis.css'
```

### * GSAP ScrollTrigger sync: THE standard pairing for this stack

```js
const lenis = new Lenis()
lenis.on('scroll', ScrollTrigger.update)

gsap.ticker.add((time) => {
  lenis.raf(time * 1000) // GSAP ticker gives seconds, Lenis wants ms
})
gsap.ticker.lagSmoothing(0)
```
When using this pattern: **do not** also run a separate `requestAnimationFrame` raf
loop - GSAP's ticker becomes the single frame driver for both libraries. This is
the #1 mistake that causes jittery/desynced scroll animations - two competing raf
loops.

Do NOT combine Lenis with GSAP's own `ScrollSmoother` - pick one smooth-scroll
engine. This project uses Lenis.

### Settings (constructor options)

| Option | Type | Default | Notes |
|---|---|---|---|
| `wrapper` | HTMLElement, Window | `window` | scroll container |
| `content` | HTMLElement | `document.documentElement` | scrolled content |
| `eventsTarget` | HTMLElement, Window | `wrapper` | listens for wheel/touch here |
| `lerp` | number | `0.1` | interpolation intensity (0-1); overrides duration/easing |
| `duration` | number | `1.2` | seconds; ignored if `lerp` set |
| `easing` | function | custom | ignored if `lerp` set |
| `orientation` | string | `vertical` | `vertical` \| `horizontal` |
| `gestureOrientation` | string | `vertical` | `vertical` \| `horizontal` \| `both` |
| `smoothWheel` | boolean | `true` | smooth wheel-initiated scroll |
| `syncTouch` | boolean | `false` | mimics touch scroll; can be unstable on iOS < 16 |
| `syncTouchLerp` | number | `0.075` | lerp during syncTouch inertia |
| `touchInertiaExponent` | number | `1.7` | syncTouch inertia strength |
| `touchMultiplier` | number | `1` | touch event multiplier |
| `wheelMultiplier` | number | `1` | wheel event multiplier |
| `infinite` | boolean | `false` | infinite scroll - needs `syncTouch: true` on touch |
| `overscroll` | boolean | `true` | like CSS `overscroll-behavior` |
| `autoRaf` | boolean | `false` | auto-run rAF loop; turn OFF if driving via GSAP ticker |
| `autoResize` | boolean | `true` | auto ResizeObserver; call `.resize()` manually if `false` |
| `autoToggle` | boolean | `false` | start/stop based on wrapper `overflow`; needs recommended CSS; Safari >17.3, Chrome >116, Firefox >128 |
| `anchors` | boolean, ScrollToOptions | `false` | smooth anchor-link scrolling |
| `allowNestedScroll` | boolean | `false` | auto-detect nested scrollables, let them scroll natively. caution perf cost (DOM tree check every scroll event) |
| `prevent` | function | `undefined` | `(node) => boolean` - manually exclude elements from smoothing |
| `naiveDimensions` | boolean | `false` | caution perf cost |
| `stopInertiaOnNavigate` | boolean | `false` | stop inertia on internal link click |
| `virtualScroll` | function | `undefined` | intercept/modify raw scroll events pre-consumption |

### Properties

`actualScroll`, `animatedScroll`, `className` (getter), `dimensions`,
`direction` (1 up / -1 down), `isHorizontal` (getter), `isScrolling`
(getter: `smooth`|`native`|`false`), `isStopped` (getter), `lastVelocity`,
`limit` (getter, max scroll), `options`, `progress` (getter, 0-1),
`rootElement` (getter), `scroll` (getter), `targetScroll`, `time`, `velocity`

### Methods

| Method | Description |
|---|---|
| `destroy()` | removes instance + listeners |
| `on(id, fn)` | subscribe to `scroll` or `virtual-scroll` |
| `raf(time)` | call every frame (ms) - required unless `autoRaf` |
| `resize()` | recompute sizes (needed if `autoResize: false`) |
| `start()` / `stop()` | resume / pause scroll |
| `scrollTo(target, options)` | see below |

`scrollTo(target, options)`:
- `target`: number (px), string (CSS selector or `top`/`left`/`start`/`bottom`/`right`/`end`), or HTMLElement
- `options.offset` (number, like `scroll-padding-top`), `.lerp`, `.duration`, `.easing`
  (per-call overrides), `.immediate` (skip animation), `.lock` (block user scroll until
  reached), `.force` (reach target even if stopped), `.onComplete`, `.userData`
  (forwarded through `scroll` events)

### Events

`scroll` (callback receives Lenis instance), `virtual-scroll` (callback receives
`{ deltaX, deltaY, event }`)

### Nested scroll handling

Simplest: `allowNestedScroll: true` (perf cost - checks DOM tree every scroll event).

Cheaper - HTML attributes:
```html
<div data-lenis-prevent>scrollable content</div>
```
Variants: `data-lenis-prevent-wheel`, `data-lenis-prevent-touch`,
`data-lenis-prevent-vertical`, `data-lenis-prevent-horizontal`

Or JS: `new Lenis({ prevent: (node) => node.id === 'modal' })`

### Anchor links

Off by default. Enable: `new Lenis({ anchors: true })`, or with options:
`new Lenis({ anchors: { offset: 100, onComplete: () => {} } })`

### Limitations (know before debugging)

- No native CSS `scroll-snap` - use the separate `lenis/snap` package
- Capped 60fps on Safari, 30fps in low-power mode (WebKit limitation, not fixable)
- Breaks inside iframes (they don't forward wheel events)
- `position: fixed` can lag on pre-M1 MacOS Safari
- `syncTouch` can misbehave on iOS < 16
- Nested scroll containers need explicit config - don't assume default behavior

### Packages

`lenis` (core) · `lenis/react` (React wrapper/hooks) · `lenis/vue` · `lenis/snap`
(scroll-snap plugin) · `lenis/framer` (no-code Framer plugin)

---

## PART 7: REACT BITS (Free, Open Source Components)

Source: https://github.com/DavidHDev/react-bits · Docs: https://reactbits.dev
License: **MIT + Commons Clause** - free for personal AND commercial use.
165+ components, growing weekly. Maintainer: David Haz (@davidhdev).

caution **Not the same as pro.reactbits.dev** - that's a separate PAID product
($99 - $299 one-time), login-gated docs, proprietary source (238+ blocks, 10+ full
templates). This section only covers the free repo. Don't fetch or fabricate Pro
content - if a paid license exists, work only from pasted source.

### Install (per-component, not a monolithic package)

```bash
# shadcn CLI (matches existing shadcn/ui workflow)
npx shadcn@latest add @react-bits/ComponentName-Variant

# or React Bits' own jsrepo CLI
npx jsrepo add ComponentName
```
4 variants per component: `JS-CSS`, `JS-TW`, `TS-CSS`, `TS-TW` - **use TS-TW**
(matches project's React + Tailwind-only standard). Always confirm exact
component name/casing on the live docs page before installing - don't guess names
from memory.

### Categories

Text Animations · Animations (fade/scale/slide wrappers, click-spark, magnetic hover)
· Components (star borders, spotlight/tilt cards) · Backgrounds (WebGL/particle/
gradient/noise)

### Official ports

Vue: https://vue-bits.dev · Svelte: https://sveltebits.xyz

### Bundled free tools (standalone, not components)

Background Studio (customize/export animated backgrounds) · Shape Magic
(inner-rounded-corner shape blending, export SVG/React/clip-path) · Texture Lab
(noise/dithering/ASCII effects on images/video) - all at https://reactbits.dev/tools

### Usage discipline (React Bits' own stated best practices)

- **Max 2-3 animated components per page** - matches the project's own
  "avoid excessive animations" standard.
- **Disable heavy effects on mobile** - static placeholder fallback instead of full
  WebGL/particle backgrounds on mobile.
- **Test on real devices**, not just dev hardware.
- Minimal dependencies, tree-shakeable - only pulls `gsap`/`three`/etc. as peer deps
  when a specific component needs them.

### Verification rule

Exact prop APIs, export names, and file paths are **not hardcoded here** - 165+
components, weekly additions, this section built from README + landing metadata,
not a full source crawl. Before writing code against a specific component: fetch its
live docs page, or ask the user to paste the source if unfetchable. Never invent
prop names or defaults.

---

## PART 8: Full Stack Wiring (how all three fit together)

1. **Lenis** owns the raf loop (via GSAP's ticker, see Part 6) - smooths native scroll.
2. **GSAP ScrollTrigger** listens to Lenis's `scroll` event (`ScrollTrigger.update`)
   so scroll-linked tweens stay frame-perfect against the *smoothed* scroll position,
   not native (jittery) scroll.
3. **React Bits** components that use ScrollTrigger internally (text reveals,
   scroll-driven backgrounds) automatically inherit this sync - no extra wiring needed
   beyond having Lenis initialized before they mount.
4. Wrap all GSAP/ScrollTrigger setup in `useGSAP({ scope: ref })` per component - 
   don't hand-roll `useEffect` cleanup.
5. Respect `prefers-reduced-motion` - none of the three libraries force this; gate
   heavy scroll-linked effects behind a media-query check in your own wrapper.
6. Don't double up smooth-scroll engines - Lenis only, not `ScrollSmoother` too.
7. Strip `markers: true` from all ScrollTrigger configs before shipping to prod.

## Quick decision reference

| Need | Use |
|---|---|
| Buttery scroll feel, horizontal/infinite scroll | Lenis |
| Scroll-snap | `lenis/snap` |
| Any tween, timeline, or scroll-triggered animation | GSAP core + ScrollTrigger |
| Character/word/line text reveal | GSAP SplitText |
| Magnetic hover / cursor-follow | `gsap.quickTo()` |
| Drag interactions | GSAP `Draggable` |
| Layout transition between two DOM states | GSAP `Flip` |
| Pre-built animated text/background/UI component | React Bits (free repo) |
| Full page blocks/templates, 350+ assets | React Bits **Pro** (paid, separate - needs own license) 


## PART 9: REACT STATE MANAGEMENT (server state vs client state)

The core mental model that resolves most state-management confusion: **is
this state the server owns, or state the browser owns?** Get that split
right and library choices become close to automatic.

### 9.1: The two categories

| | Server state | Client state |
|---|---|---|
| Owned by | The backend - you display a local copy | The browser - your app fully owns it |
| Examples | User profiles, product lists, orders, search results, dashboard metrics | Modal open/closed, active tab, theme, unsubmitted form draft, wizard step |
| Needs | Caching, deduplication, background refetch, retries, invalidation | Simple get/set, no server sync |
| Tool | **TanStack Query** (formerly React Query) | **Zustand** (or Context for low-frequency values) |

**Never sync server state into a client-state store** (e.g. fetching a
product list and dumping it into Zustand) - this creates two sources of
truth, stale-data bugs, and forces you to hand-roll cache invalidation
TanStack Query already solves. This is the single most common
state-management anti-pattern in current React codebases.

### 9.2: TanStack Query for anything fetched from an API

```jsx
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query'

function ProductList() {
  const { data, isLoading, error } = useQuery({
    queryKey: ['products', categoryId],
    queryFn: () => fetchProducts(categoryId),
  })
  // handles caching, refetching, loading/error states, deduplication automatically
}

function useCreateOrder() {
  const queryClient = useQueryClient()
  return useMutation({
    mutationFn: createOrder,
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['orders'] })
    },
  })
}
```
Handles loading/error states, caching, background refetching, and
invalidation with minimal boilerplate - this is the current standard for
essentially all async/server data in React, not just a nice-to-have
convenience library.

### 9.3: Zustand for the client state that's left

```jsx
import { create } from 'zustand'

const useCartUIStore = create((set) => ({
  isCartOpen: false,
  toggleCart: () => set((state) => ({ isCartOpen: !state.isCartOpen })),
}))
```
Default choice for new client-side stores - small API, no provider wrapping
needed, selector-based subscriptions (components only re-render when the
specific slice they read changes). Use for genuinely global UI state: auth
session flag, sidebar/cart open state, theme - never for data that came
from an API.

### 9.4: React Context - dependency injection, not a performance store

Context is built into React but is **not** a general state-management
tool - every consumer re-renders when the provider value changes, with no
selective-subscription mechanism. Correct use: **low-frequency,
widely-read values** - theme, locale, feature flags, current authenticated
user object. Wrong use: anything that changes often or is read by
performance-sensitive components (that's what Zustand/TanStack Query are
for).

### 9.5: Local state stays local

Not every piece of state needs to be global. A modal's open/closed state, a
dropdown's selected value, a single form field's value - these are local
`useState`/`useReducer` concerns. **Default to local state; only promote to
a global store when multiple, genuinely unrelated components need the same
data.** Lifting state to global stores prematurely creates unnecessary
coupling and makes components harder to reuse or test in isolation.

### 9.6: Decision tree
Is it fetched from an API / owned by the backend?
→ TanStack Query

Is it read-mostly, changes rarely, needed by many components?
→ React Context (theme, locale, feature flags, current user)

Is it shared client-only state, changes more often, needs selective re-renders?
→ Zustand

Is it used by only one component or its direct children?
→ useState / useReducer, keep it local

Could the URL hold this instead? (filters, active tab, pagination page)
→ Put it in the URL (search params) before reaching for any store - 
it's shareable, back-button-friendly, and needs no state library at all

### 9.7: Redux Toolkit - still has a place, just not the default anymore

Reserve for large teams (5+ engineers) on complex apps (15+ screens)
genuinely needing time-travel debugging, strict architectural enforcement,
or its specific middleware ecosystem (RTK Query, sagas). For most projects
at this stack's scale, TanStack Query + Zustand covers the same ground with
substantially less boilerplate - don't reach for Redux by default or by
habit from a previous job.






## PART 10: UNIVERSAL DEVICE SUPPORT CHECKLIST

Honest framing first: no library or file *guarantees* every device works - 
GSAP, Lenis, R3F etc. are not responsive by themselves; responsiveness is a
property of how you build with them. This checklist is what makes that claim
actually true for a project, device by device. Treat it as a pre-launch gate,
not a nice-to-have.

### 10.1: Breakpoint strategy (content-driven, not device-driven)

Fixed device-name breakpoints ("mobile/tablet/desktop") break down with modern
hardware - foldables and modern tablets straddle the classic boundaries. Set
breakpoints where **your layout** actually needs to change, not where a device
"should" fall:

```css
/* Reference ranges - adjust to where YOUR content actually breaks, not blindly */
/* 320-599px   : small phones */
/* 600-899px   : large phones / small foldables (unfolded) / phablets - commonly neglected, test explicitly */
/* 900-1199px  : tablets, foldables (unfolded), small laptops */
/* 1200-1599px : laptops, standard desktop */
/* 1600px+     : large desktop, ultra-wide monitors */
```

Known problem zones to explicitly test, not assume away:
- **600-900px** - historically the most neglected range; most frameworks jump
  straight from "mobile" (768px) to "desktop" (1024px) and leave this band
  either a stretched mobile layout or a cramped desktop one
- **iPad Mini** - reports ~744px, falls between typical mobile/tablet
  breakpoints
- **Foldables (Galaxy Z Fold, Pixel Fold)** - ~380px closed, ~836px+ open.
  These devices change viewport width *at runtime* without a page reload - 
  test resizing live, not just at fixed widths
- **Surface Pro / 2-in-1 laptops** - 912-1368px depending on mode, sits
  between "tablet" and "desktop"
- **Ultra-wide/4K (2560px+)** - always cap content width (e.g. `max-width:
  1600-1800px` on a centered container) or text/layout stretches unreadably

### 10.2: Container queries (component-level, complements breakpoints)

Container queries now have broad modern-browser support and solve what media
queries structurally can't: a component that must adapt based on *where it's
placed* (sidebar vs. full-width), not just total screen size.

```css
.card-wrapper {
  container-type: inline-size;
  container-name: card;
}
@container card (min-width: 400px) {
  .card { flex-direction: row; }
}
```
**Decision rule:** media queries for page-level layout (nav pattern, grid
structure); container queries for component-level adaptation (a card that
looks different in a sidebar vs. a wide grid). Use both together when needed - 
they're complementary, not competing.

**Test method:** don't just resize the browser window - use devtools to
resize an individual container independent of the viewport, confirming the
component responds to *its own* box, not just screen width.

### 10.3: Touch targets & input method (not just screen size)

- Minimum touch target: **44×44px** (Apple HIG) to **48×48px** (Material
  Design) - treat 48px as the safe universal floor, especially with foldables
  and varied pixel densities in play
- Never assume hover = available. Use `@media (hover: hover) and
  (pointer: fine)` to gate hover-only interactions (tooltips-on-hover,
  hover-reveal menus) - touch devices need a tap-based equivalent, not a
  broken hover state that never triggers
- `@media (pointer: coarse)` - touch/stylus; `(pointer: fine)` - mouse/trackpad.
  A Surface Pro or iPad with a stylus can report differently than you'd guess - 
  test input-method logic on an actual touch+mouse hybrid device if the
  product will see one

### 10.4: Low-power, low-bandwidth, and old/e-ink devices (graceful degradation)

Heavy WebGL/3D (Part 1 of `design-master.md`), particle backgrounds, and smooth-
scroll libraries are **not appropriate everywhere** - some devices should get a
deliberately reduced experience, not a broken one:

```js
// Network Information API - adapt to connection quality (broad support, not universal)
if (navigator.connection) {
  const { effectiveType, saveData } = navigator.connection
  if (saveData || effectiveType === 'slow-2g' || effectiveType === '2g') {
    // serve static image instead of video/WebGL hero, skip particle backgrounds
  }
}
```
```css
/* prefers-reduced-data - respect explicit user data-saving preference */
@media (prefers-reduced-data: reduce) {
  .hero-video { display: none; }
  .hero-fallback-image { display: block; }
}
```
- `navigator.deviceMemory` and `navigator.hardwareConcurrency` - rough
  signals for low-end device CPU/RAM, useful to gate whether to even attempt
  a Three.js scene vs. show a static render
- **Battery Status API is not a reliable tool for this anymore** - Chrome
  heavily throttles/rounds it now (privacy fingerprinting concerns) and other
  major browsers have restricted or dropped it. Don't build a load-bearing
  feature on battery-level detection; use `prefers-reduced-data` and
  connection-type signals instead, which are the more honestly-supported path.
- **E-ink devices (Kindle-class browsers) and smart-display/TV browsers**:
  assume no smooth scroll, no WebGL, minimal JS animation budget. These are
  edge cases where "does the content render and remain readable" is the whole
  bar - don't chase parity with a flagship-phone experience here. A static,
  fast, high-contrast fallback is the correct target, not a scaled-down
  version of the full animated build.

### 10.5: Cross-platform input & OS quirks (iOS vs Android vs desktop)

- **iOS Safari** - historically the most restrictive: no native scroll-linked
  CSS timelines until Safari 18+ (verify current version before relying on
  `animation-timeline`), viewport height (`100vh`) includes the address bar
  and causes layout jumps - use `100dvh` (dynamic viewport height) instead of
  `100vh` for any full-screen mobile section
- **Android fragmentation** - wildly variable GPU power across price tiers;
  a mid-range Android phone is a more realistic "worst case" perf target than
  an iPhone, since iOS hardware is comparatively narrow in range
- Test both **portrait and landscape** explicitly on mobile - a pinned
  ScrollTrigger section or a fixed-height hero that works in portrait can
  break entirely in landscape on a phone (much shorter viewport height)
- Safe-area insets for notches/dynamic island/home-indicator:
```css
padding-top: env(safe-area-inset-top);
padding-bottom: env(safe-area-inset-bottom);
```

### 10.6: Motion & accessibility gate (applies across every library in both files)

```css
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
    scroll-behavior: auto !important;
  }
}
```
This single query must gate GSAP, Motion, Reanimated, Lenis, native CSS
animation-timeline, and 3D auto-rotation - check it once in a shared utility,
not per-library. A device/OS reporting reduced-motion is not a "nice to
support" - treat it as a hard requirement same as WCAG contrast.

### 10.7: Pre-launch device test matrix (minimum real coverage)

Simulated devtools resizing is not sufficient on its own - at minimum, verify
on real hardware or real device cloud services (not emulation alone) across:

| Category | Minimum real-device check |
|---|---|
| Small phone | iPhone SE-class or small Android (~375px width) |
| Large phone | iPhone Pro Max-class or large Android (~430px width) |
| Foldable | Test both folded AND unfolded states, live-resize if possible |
| Tablet portrait + landscape | iPad-class, both orientations |
| Small laptop | ~1280-1366px |
| Large desktop | 1920px+ |
| Ultra-wide (if audience plausibly has one) | 2560px+ |
| Low-end Android | Mid/low-tier device - the real perf floor, not a flagship |
| Slow network | Throttle to 3G/slow-4G in devtools at minimum |
| Reduced motion ON | OS-level toggle, confirm animations actually stop |
| Touch-only | No mouse - confirm nothing requires hover to be usable |

If a feature can't be verified on real hardware (e.g. no Kindle on hand),
build the static/no-JS fallback deliberately and confirm content still reads
correctly with animations/WebGL/scroll-libraries disabled entirely - this is
the actual bar for "no device left behind," not literally testing every SKU
that exists.