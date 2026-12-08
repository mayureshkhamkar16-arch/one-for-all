---
name: design
description: "Master reference for modern frontend/mobile design - 3D (Three.js/R3F), motion libraries (Framer Motion, Reanimated, Lottie, Rive, native CSS), typography systems, color psychology, transitions, and UI/UX design logic. Use for any visual design decision, animation library choice, 3D web element, typography scale, or color palette work across web and mobile."
---

# Design- 3D, Motion, Typography, Color, UI/UX Reference

Companion file to `lenisap-bits.md` (Lenis + GSAP + React Bits). This file covers
everything *outside* that stack: 3D, alternative/mobile motion libraries, native CSS
motion, and the design-judgment layer (typography, color, transitions, human
perception) that decides *how* to use all of it.

**Honesty note up front:** design taste can't be fully "solved" from search results
 - what follows is verified library facts + genuinely evidence-backed design
principles, not a substitute for iterating against your actual eye and actual users.
Where a claim is contested or culture-dependent (most color psychology), that's
flagged rather than stated as universal law.

---

## PART 1: 3D ON THE WEB

### Three.js (the foundation)

Low-level WebGL library. Almost never used raw in a React project - use
react-three-fiber instead (below). Know it exists because R3F is "just" Three.js in
JSX; any Three.js tutorial/concept transfers directly.

### React Three Fiber (R3F): the standard choice for 3D in React

Source: https://github.com/pmndrs/react-three-fiber · Maintainer: Poimandres (pmndrs)

```bash
npm install three @react-three/fiber
```
Version pairing matters: `@react-three/fiber@8` → React 18, `@react-three/fiber@9`
→ React 19. Match your project's React major version exactly.

Core mental model: R3F is a **React renderer** for Three.js, not a wrapper - 
`<mesh />` compiles directly to `new THREE.Mesh()`. Zero overhead, components render
outside React's own tree, and any new Three.js feature is available immediately
without waiting on R3F updates.

```jsx
import { Canvas, useFrame } from '@react-three/fiber'
import { OrbitControls } from '@react-three/drei'

function Box() {
  const ref = useRef()
  useFrame((state, delta) => { ref.current.rotation.y += delta })
  return (
    <mesh ref={ref} scale={0.6}>
      <boxGeometry />
      <meshStandardMaterial />
    </mesh>
  )
}

export default function App() {
  return (
    <Canvas dpr={[1, 2]} camera={{ fov: 25 }}>
      <ambientLight intensity={0.5} />
      <pointLight position={[10, 10, 5]} />
      <Box />
      <OrbitControls />
    </Canvas>
  )
}
```
- `dpr={[1, 2]}` - clamp device pixel ratio between 1-2 (prevents murdering
  performance on high-DPI mobile screens by rendering at native 3x resolution)
- Always wrap loaders (`useGLTF`, `useTexture`) in `<Suspense>` with a fallback

### @react-three/drei: essential companion (near-mandatory alongside R3F)

```bash
npm install @react-three/drei
```
"An ecosystem in itself" - pre-built helpers so you're not hand-rolling camera
controls, loaders, environment maps, and text-in-3D from scratch:
- `OrbitControls`, `Environment` (HDRI lighting/reflections), `useGLTF`
  (load .glb/.gltf models), `useTexture`, `Html` (render real DOM inside a 3D
  scene, e.g. tooltips anchored to a 3D point), `Instances`/`Instance`
  (efficient repeated geometry), `useProgress` (loading bar)

### Other pmndrs ecosystem packages (add only as needed)

| Package | Use |
|---|---|
| `@react-three/gltfjsx` | CLI - converts a `.gltf`/`.glb` file into a ready-made JSX component |
| `@react-three/postprocessing` | Bloom, depth-of-field, chromatic aberration, etc. |
| `@react-three/uikit` | Actual UI components (buttons, panels) rendered *inside* WebGL - for in-scene UI, not page UI |
| `@react-three/flex` | Flexbox layout logic for 3D object positioning |
| `leva` | Debug/tweak-panel GUI (adjust values live while developing) |

### Getting 3D models

Free sources: **polyhaven.com** (HDRIs, textures, models), **sketchfab.com**
(huge free+paid model library). Workflow: download `.glb`, run `gltfjsx` on it to
get a typed JSX component, drop into your R3F scene.

### When to actually use 3D (judgment call, not a library fact)

3D web elements are expensive - bundle size (Three.js core alone is significant),
GPU load, and mobile battery/thermal cost. Reserve for: hero-section centerpiece
moments, product visualizers/configurators, portfolio pieces where 3D IS the point.
Don't use 3D as decoration on content-heavy pages (docs, dashboards, forms) - it
fights the project's own perf-first standard. Always provide a static image
fallback for reduced-motion/low-end-device users.

---

## PART 2: REACT ANIMATION: FRAMER MOTION (now "Motion")

Source: https://motion.dev · Maintainer: Matt Perry
Renamed from `framer-motion` to `motion` in late 2024; still commonly called
"Framer Motion." Package import path for React: `motion/react`.
**Fully open source, MIT license, free for commercial use** - no Framer
subscription required despite the shared name/origin with the Framer design tool.

Two builds:
- `motion` - framework-agnostic (~12KB gzipped), works with vanilla JS/Vue/Svelte
- `motion/react` (what "Framer Motion" means in a React context) - adds layout
  animations, `AnimatePresence`, gesture support (~31KB gzipped)

### Install

```bash
npm install motion
```
```jsx
import { motion } from "motion/react"
```

### Core pattern: replace `<div>` with `<motion.div>`

```jsx
<motion.div
  initial={{ opacity: 0, y: 20 }}
  animate={{ opacity: 1, y: 0 }}
  transition={{ duration: 0.4, ease: "easeOut" }}
/>
```

### Variants (named animation states, orchestrated parent→child)

```jsx
const container = {
  hidden: {},
  visible: { transition: { staggerChildren: 0.08, delayChildren: 0.1 } }
}
const item = { hidden: { opacity: 0, y: 24 }, visible: { opacity: 1, y: 0 } }

<motion.ul variants={container} initial="hidden" animate="visible">
  <motion.li variants={item} />
  <motion.li variants={item} />
</motion.ul>
```
Reference variant names as strings instead of passing inline objects - this is
what enables parent-orchestrated staggered children.

### AnimatePresence: exit animations (mount/unmount)

```jsx
<AnimatePresence>
  {show && (
    <motion.div key="unique-key" exit={{ opacity: 0 }} />
  )}
</AnimatePresence>
```
Three requirements or exit animations silently fail: (1) `AnimatePresence` wraps
the conditional itself, NOT placed inside it, (2) the motion component has a
unique `key` prop, (3) it's a direct child of `AnimatePresence`.

### Gestures

```jsx
<motion.button whileHover={{ scale: 1.05 }} whileTap={{ scale: 0.95 }} drag />
```
`whileHover`, `whileTap`, `whileDrag`, `whileFocus`, `whileInView` (scroll-triggered
 - fires when element enters viewport, the Motion equivalent of a basic ScrollTrigger).

### Layout animations (FLIP technique, shared-element transitions)

```jsx
<motion.div layout />           // animates automatically when layout changes
<motion.div layoutId="card-1" /> // shared-element transition between two components with matching layoutId
```
`layout` is expensive (triggers layout recalculation) - use sparingly. For
aspect-ratio-only changes, prefer `layout="position"` (cheaper).

### Accessibility

```jsx
import { useReducedMotion, MotionConfig } from "motion/react"
<MotionConfig reducedMotion="user">...</MotionConfig>
```
One line to auto-disable transform/layout animations for
`prefers-reduced-motion` users - no manual media-query branching needed.

### Common pitfalls

- Don't animate `height` directly - use `max-height` + `overflow: hidden`, or let
  `AnimatePresence` handle it
- Springs without explicit `duration` run until the physics settle naturally - 
  can hit 2+ seconds on low-end devices; set an explicit duration for predictability
- Keep interactive-element durations under 300ms (buttons, toggles, tabs); reserve
  400ms+ for page transitions/decorative moments - matches general motion-design
  convention below in Part 6

### GSAP vs Motion: when to use which

| | GSAP | Motion (Framer Motion) |
|---|---|---|
| Best for | Complex timelines, scroll storytelling, SVG morphing, brand-narrative animation | UI state transitions, route/modal enter-exit, list reordering, gesture-driven interactions |
| React integration | Manual (`useGSAP` hook) | Native (built for React first) |
| Learning curve | Steeper, imperative | Declarative, closer to React's own mental model |

Production teams commonly run **both** - Motion for everyday UI state
(modals, route transitions, hover/tap), GSAP+ScrollTrigger for hero/narrative
scroll sequences. Not mutually exclusive.

---

## PART 3: MOBILE ANIMATION (React Native / Expo)

### React Native Reanimated: the foundation (v3/v4)

Docs: https://docs.swmansion.com/react-native-reanimated/ · Maintainer: Software
Mansion

Runs animations on the **native UI thread**, bypassing the JS bridge entirely - 
this is the entire reason it exists over the legacy `Animated` API, which runs on
the JS thread and janks under load.

```bash
npx expo install react-native-reanimated
```

```jsx
import { useSharedValue, useAnimatedStyle, withSpring, withTiming } from 'react-native-reanimated'

function Box() {
  const scale = useSharedValue(1)
  const style = useAnimatedStyle(() => ({
    transform: [{ scale: scale.value }]
  }))
  return <Animated.View style={style} onTouchStart={() => { scale.value = withSpring(1.2) }} />
}
```
- `useSharedValue` - "state for motion": mutable, lives on UI thread, does NOT
  trigger a React re-render when updated. Distinct from `useState` ("state for UI
  logic": triggers re-renders, belongs on JS thread).
- `withSpring()` - physics-based, reacts to velocity/overshoot, best for gestures
- `withTiming()` - fixed-duration, best for predictable UI transitions
- `.value` - read/write the current value inside worklets (functions that run on
  the UI thread - `useAnimatedStyle`, gesture handlers, etc.)

### react-native-gesture-handler: pairs with Reanimated for interactions

```jsx
import { Gesture, GestureDetector } from 'react-native-gesture-handler'

const pan = Gesture.Pan().onUpdate((e) => { translateX.value = e.translationX })
<GestureDetector gesture={pan}>
  <Animated.View style={animatedStyle} />
</GestureDetector>
```
Must wrap the app root in `<GestureHandlerRootView>`. Handles pan, pinch, rotation,
tap, long-press - native touch recognition, not JS-simulated.

### Reduced motion (mobile)

```jsx
import { useReducedMotion } from 'react-native-reanimated'
```
Same principle as web - check this before running heavy animations, respect OS-level
accessibility setting.

### Moti: declarative wrapper over Reanimated (optional, for simpler syntax)

Source: https://github.com/nandorojo/moti · MIT license
Works on React Native **and web** (universal).
```jsx
import { MotiView } from 'moti'
<MotiView from={{ opacity: 0 }} animate={{ opacity: 1 }} />
```
Framer-Motion-like declarative API on top of Reanimated. `moti/interactions` uses
Reanimated shared values + Gesture Handler directly (not React state) so
press/hover interactions cause **zero re-renders** - purely native-thread.
caution Moti v0.30 still targets Reanimated 3, not 4 - verify compatibility before
mixing with newer Reanimated APIs.

### Which to reach for

- Raw `Animated` API (React Native core) - legacy, avoid for new work, JS-thread jank
- **Reanimated** - the correct default for any real mobile animation work
- **Moti** - if you want Framer-Motion-style declarative syntax without hand-writing
  worklets for simple cases; drop to raw Reanimated for anything complex

---

## PART 4: DESIGNER-AUTHORED ANIMATION (Lottie vs Rive vs CSS)

The three-way split as of 2026, verified across current comparisons:

| | **Lottie** | **Rive** | **CSS Animations** |
|---|---|---|---|
| Format | JSON (or `.lottie` binary) | `.riv` binary | Native, no file |
| Origin | After Effects export (Bodymovin plugin) | Purpose-built editor (closer to Figma than AE) | Browser-native |
| Best for | Playback-based: loading spinners, onboarding illustrations, brand logo animations | **Stateful, interactive** animations: buttons with idle/hover/loading/success states, character-driven UI, game-like interfaces | UI micro-interactions: button/icon transitions, simple hover states |
| Interactivity model | Play/pause/reverse/scrub - logic lives in your app code | State machines defined *inside* the Rive file itself - designer changes behavior without a code change | Split across CSS + JS |
| File size | Larger (JSON) | 50-80% smaller than equivalent Lottie (binary) | Zero (no asset) |
| Runtime cost | `lottie-web` ~moderate; `@lottiefiles/dotlottie-web` lighter (~50KB) | ~200KB WASM renderer overhead | Zero JS overhead - GPU-composited |
| Ecosystem | Native support in Webflow, Framer, huge LottieFiles marketplace | Newer, growing fast, less third-party tool support | Universal |

**Decision rule:** Lottie for "designer exported this from After Effects and it
just plays." Rive when the animation needs to *respond to app state* (a button
whose animation depends on request status, a mascot that reacts to user actions).
CSS for everything that's fundamentally a UI transition, not an illustration.

---

## PART 5: NATIVE CSS MOTION (no JS, browser-native, verified 2026 support)

These two specs let you build scroll-driven and page-transition effects with
**zero JavaScript and zero runtime cost** - genuinely worth knowing given this
project's performance-first standard, since native CSS animations run fully on
the compositor thread.

### Scroll-driven animations (`animation-timeline`)

Two timeline types:
- `scroll()` - progress tied to a scroll container's scroll position. Use for:
  progress bars, parallax backgrounds, reading-position indicators.
- `view()` - progress tied to an element's visibility *within* the viewport
  (enters → 0%, fully past → 100%). Use for: reveal-on-scroll, entrance/exit
  effects - the CSS-native equivalent of a basic ScrollTrigger `toggleActions`.

```css
.reveal {
  animation: fade-in linear both;
  animation-timeline: view();
  animation-range: entry 0% cover 40%; /* when it starts/ends relative to viewport */
}
@keyframes fade-in {
  from { opacity: 0; transform: translateY(40px); }
  to   { opacity: 1; transform: translateY(0); }
}
```
`view()` accepts an axis (`block`/`inline`/`x`/`y`, default `block`) and optional
inset values controlling when the element counts as "in view" - analogous to
ScrollTrigger's `start`/`end` strings but purely declarative.

**Browser support (mid-2026, verified):** Chrome 115+, Edge 115+, Firefox 132+,
Safari 18+ - roughly 84% global coverage. Use
`@supports (animation-timeline: scroll())` for progressive enhancement/fallback.

**Performance rule:** only animate `transform` and `opacity` here - same rule as
everywhere else in this stack. Animating `width`/`height`/`margin` still triggers
layout even inside a scroll timeline; use `scaleX`/`scaleY`/`translate` instead.
Don't preemptively set `will-change` - the browser auto-promotes layers for
scroll-timeline animations.

**When to prefer this over Lenis+GSAP ScrollTrigger:** simple reveal-on-scroll,
progress bars, basic parallax where you don't need Lenis's smoothed-scroll feel or
GSAP's pinning/scrubbing sophistication. For pinned sections, horizontal scroll
takeovers, or anything needing the *smoothed* scroll feel Lenis provides, stick
with the GSAP+Lenis stack - native CSS scroll-timelines don't smooth the underlying
scroll, they just read its position.

### View Transitions API (page/state transitions)

```js
document.startViewTransition(() => {
  // update the DOM here - React state change, route change, etc.
})
```
Browser automatically crossfades/morphs between old and new DOM state - captures
a screenshot of both, animates between them. For cross-document (traditional MPA
page navigation) transitions, use the `@view-transition` at-rule - zero JS needed:
```css
@view-transition { navigation: auto; }
```
Pair an element across states with `view-transition-name` to get a morphing
"shared element" effect (e.g. a thumbnail growing into a full image) without
manually calculating positions - the browser interpolates it.

Same-document transitions (SPA route changes) have wide support; cross-document
(MPA) transitions and scroll-driven animations are newer - verify current support
before shipping if targeting older Safari/Firefox specifically.

### `prefers-reduced-motion` (mandatory, not optional)

```css
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
  }
}
```
This applies across the ENTIRE stack in this file - GSAP, Motion, Reanimated,
native CSS, all of it. Check it once at the top of a project (a shared hook/utility)
rather than re-implementing per-library.

---

## PART 6: TYPOGRAPHY SYSTEMS

### Modular type scale (the correct way to pick font sizes: never invent sizes ad hoc)

Pick a base size (16px/1rem for body is standard) and a ratio; every other size is
base × ratio^n. This replaces guessing at "14px, 18px, 24px" with a mathematically
harmonious, predictable set.

| Ratio name | Value | Feel | Best for |
|---|---|---|---|
| Minor 2nd | 1.067 | Very subtle | Dense UI, dashboards |
| Major 2nd | 1.125 | Subtle | Apps, mobile |
| Minor 3rd | 1.2 | Moderate-subtle | Interfaces, applications |
| Major 3rd | 1.25 | Moderate | Balanced - general purpose |
| Perfect 4th | 1.333 | Bold | Marketing sites, blogs |
| Golden Ratio | 1.618 | High drama | Landing pages, editorial, hero sections |

**Rule of thumb:** landing/marketing pages want HIGH contrast between heading and
body (bigger ratio, e.g. 1.333-1.618) to direct attention hard toward hero
copy/CTAs. Dashboards/apps/content-dense UI want LOW contrast (1.125-1.2) because
heading hierarchy matters less than scanability - this directly maps onto the
kind of split between a GenZ storefront landing page and admin/order-management
tooling.

Define 6-8 named sizes, never more - excess options create inconsistency:
```css
:root {
  --text-xs: 0.75rem;
  --text-sm: 0.875rem;
  --text-base: 1rem;
  --text-lg: 1.25rem;
  --text-xl: 1.563rem;
  --text-2xl: 1.953rem;
  --text-3xl: 2.441rem;
  --text-4xl: 3.052rem;
}
```
Round awkward decimals to clean numbers if it helps a design system stay
memorable - perfect mathematical purity isn't required, consistency is.

### Fluid typography (`clamp()`): scales continuously, no breakpoint jumps

```css
h1 { font-size: clamp(2rem, 5vw, 4rem); }
/* min 2rem, scales with viewport width, caps at 4rem */
```
This is the modern replacement for separate mobile/desktop font-size breakpoints - 
smoother, less code, works naturally with fluid grid/flex layouts.

### Units and accessibility (non-negotiable per WCAG)

- Always size in `rem`/`em`, never fixed `px`, for font-size - `px` ignores the
  user's browser zoom/font-size preference, which is an accessibility failure
- Body text minimum 16px (1rem); many production sites go 17-18px for comfort
- Text must resize to 200% without breaking layout (WCAG requirement)
- Contrast: 4.5:1 minimum for body text, 3:1 for large text (WCAG AA) - this is a
  hard accessibility floor, not a style preference

### Web font loading (performance)

- Ship **WOFF2** only - smallest, best-compressed, universally supported in
  2026; you don't need WOFF/TTF fallbacks anymore
- `font-display: swap` - text renders immediately in a fallback font, swaps to
  the web font when it loads. Prevents invisible-text-during-load (FOIT)
- Subset aggressively - a Latin-only subset of a variable font like Inter can
  drop from hundreds of KB to tens

---

## PART 7: COLOR: WHAT'S ACTUALLY EVIDENCE-BACKED VS. FOLK WISDOM

**Honesty first:** "red means danger, blue means trust" pop-psychology color
charts overstate universality. The real, better-supported picture:

### What research actually supports

- Color is processed by the brain in roughly 150ms - before conscious/verbal
  evaluation. First impressions genuinely form on color before anything else on
  a page is "read."
- Color-based first impressions of trustworthiness/quality form within roughly
  50-90ms - this is about *speed of impression formation*, not that any single
  color has a fixed universal meaning.
- Color meaning is **strongly cultural and contextual**, not universal - the
  same color legitimately means different, sometimes opposite, things across
  cultures. Any "color chart" claiming universal meaning should be treated as a
  generalization with major exceptions, not a rule.
- Within a single cultural/market context (e.g. Western consumer web), broad
  *directional* patterns do show up repeatedly in industry practice: blue
  associated with trust/finance/tech, green with success/eco/finance-positive,
  red with urgency/alerts/entertainment-excitement, yellow with attention/
  youthful energy - but these are conventions reinforced by repeated brand usage
  (Netflix red, PayPal/Facebook blue), not fixed neurological facts.
- Blue is the most broadly preferred color across cultures/genders in survey
  data (roughly 57% men, 35% women citing it as a favorite) - this is the one
  genuinely cross-cultural finding with the most consistent support.
- A/B test results on color (e.g. red vs. green CTA buttons) are famously
  context-dependent - the same color "wins" in one test and "loses" in another
  because contrast against the surrounding palette matters more than the
  color's absolute hue. There is no universally "best" CTA color.

### Practical workflow (what to actually do)

1. Start from brand persona / desired emotional register (trust? urgency? calm?
   playful?), not from a color-meaning chart in isolation.
2. Check industry convention for the category - deviating from it isn't wrong,
   but should be a deliberate choice (e.g. a red-branded fintech app is a bold
   choice that needs strong other trust signals to compensate).
3. Verify cultural fit for the actual target market - do not assume Western
   color conventions transfer globally without checking, especially for exports/
   international-buyer-facing work.
4. Prioritize **contrast** over any specific hue choice - a CTA button's
   effectiveness is driven more by standing out against its surroundings than by
   which color it is.
5. Test with the specific audience rather than trusting a generic claimed
   conversion percentage from an unrelated industry's case study.
6. Accessibility constraint that overrides all psychology: ~8% of men and ~0.5%
   of women have some color vision deficiency (~300M people). Never encode
   meaning in color alone (e.g. red=error, green=success) without a secondary
   signal (icon, text label, shape).

### Dark mode (now table stakes, not optional)

Roughly 82% adoption among users who have the option to choose it - support both
light and dark themes as a default expectation, not an extra.

---

## PART 8: TRANSITIONS, MICRO-INTERACTIONS, MOTION TIMING (design logic)

### Duration conventions (cross-library, this is a design-judgment standard)

- **Micro-interactions** (button press, toggle, checkbox, small hover state):
  under 200-300ms - anything longer feels laggy/unresponsive for a direct
  response to user input
- **Component transitions** (modal open, dropdown, tab switch): 200-400ms
- **Page/section transitions, hero entrances**: 400-800ms - can afford to be
  slower since it's not blocking further immediate interaction
- **Decorative/ambient motion** (background particles, slow parallax): no strict
  cap, but must never compete for attention with functional UI

### Easing intent (pairs with the GSAP/Motion ease vocabulary in `lenisap-bits.md`)

- `ease-out` (fast start, slow settle) - the default for anything entering the
  screen or responding to user action; feels responsive and natural
- `ease-in` (slow start, fast exit) - for elements leaving the screen
- `ease-in-out` - for anything that moves between two states neither of which is
  "rest" (e.g. a toggle sliding between two positions)
- Overshoot/spring/bounce eases (`back.out`, spring physics) - use sparingly, for
  moments that should feel *playful* or *alive* - overusing them across
  everything reads as unpolished rather than premium

### Where transitions should exist at all (restraint is part of the craft)

Per React Bits' own stated best practice (already in `lenisap-bits.md`): not every
element needs a transition. Reserve motion for:
1. State changes that benefit from continuity (so the user doesn't lose track of
   what changed) - this is motion's actual *functional* job, not just decoration
2. Directing attention to what matters most on entrance (stagger reveals on hero
   content, not on every single list item on every page)
3. Confirming an action succeeded (button press feedback, form submit confirmation)

If removing an animation doesn't make the interface harder to understand or less
alive-feeling, it was probably decorative rather than functional - decorative
motion should be used deliberately and sparingly, not as default behavior.

---

## PART 9: LIBRARY DECISION MATRIX (whole toolkit, one table)

| Need | Reach for |
|---|---|
| Smooth native scroll feel | Lenis (see `lenisap-bits.md`) |
| Scroll-linked/pinned/scrubbed animation, complex timelines | GSAP + ScrollTrigger |
| Text reveal (chars/words/lines) | GSAP SplitText |
| Magnetic hover, cursor-follow | `gsap.quickTo()` |
| React UI state transitions (modal, route, list reorder) | Motion (Framer Motion) |
| Simple reveal-on-scroll, progress bar, no JS wanted | Native CSS `animation-timeline` |
| Page/route crossfade transition | View Transitions API |
| Mobile app animation (any) | Reanimated (+ Gesture Handler) |
| Mobile, want simpler declarative syntax | Moti (on top of Reanimated) |
| Designer-exported illustration, plays once/loops | Lottie |
| Stateful interactive animation (button w/ states, mascot) | Rive |
| Pre-built animated component, don't want to build from scratch | React Bits (free repo, see `lenisap-bits.md`) |
| 3D hero/product visualizer/portfolio piece | React Three Fiber + drei |
| Choosing font sizes | Modular type scale (Part 6) |
| Choosing a color palette | Brand persona → industry convention check → cultural fit → contrast (Part 7) - not a color-meaning chart alone |

---

## Verification discipline (applies to this whole file)

Library APIs shift fast (Motion's rename, GSAP's 2025 free-ification, Reanimated
4 vs Moti still on 3, evolving browser support percentages). Before shipping code
against anything version-sensitive here - check the current install command and
version compatibility against the library's live docs at build time, especially
for: React Native Reanimated + Moti compatibility, R3F major version vs React
version, and browser support percentages for native CSS scroll-timelines if
targeting older browsers. This file is a strong starting reference, not a
substitute for a final version check.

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


---

## PART 11: ACCESSIBILITY (a11y) - WCAG 2.2 DEEP DIVE

Accessibility is not a separate concern from design - it makes products work
for more people, improves SEO (semantic HTML, alt text, heading structure
matter for both), and in many jurisdictions is a legal requirement. WCAG 2.2
is the current standard as of 2026; WCAG 3.0 is still in early draft - WCAG
2.2 AA is the practical compliance target through at least 2028-2030.

### 11.1: The four POUR principles (framework under every WCAG rule)

| Principle | Means |
|---|---|
| **Perceivable** | Information presentable in ways users can perceive - alt text, captions, color contrast |
| **Operable** | UI operable by everyone - full keyboard nav, no traps, no seizure triggers |
| **Understandable** | Clear error messages, predictable navigation, labels on inputs |
| **Robust** | Works with current and future assistive tech - valid semantic HTML, correct ARIA |

### 11.2: Automated tools (run in CI - fast first pass, NOT a complete audit)

Automated scanners catch roughly **30-57% of WCAG violations** - mainly
contrast failures, missing alt text, missing labels. They cannot catch focus
management, keyboard traps, or the actual screen-reader experience. Use as a
CI gate that catches regressions early, not a substitute for manual testing.

- **axe-core** - most widely used (~57% catch rate), npm package or browser
  extension, integrates into Vitest/Playwright - add to CI pipeline
- **WAVE** (WebAIM) - browser extension, good for visual overlays of errors
  and structural elements
- **Lighthouse** (Chrome DevTools built-in) - quick initial scan, not comprehensive
- **Chrome DevTools accessibility panel** - inspect the accessibility tree
  directly to see what a screen reader actually receives

### 11.3: Keyboard navigation (manual only - tools miss most of this)

Every interactive element must be reachable and operable by keyboard alone.
Tab through the entire page/flow manually - no automated tool reliably
evaluates whether the focus path makes sense to someone who cannot see the screen.

**Standard keyboard interactions:**
- `Tab` / `Shift+Tab` - forward/backward through interactive elements
- `Enter` / `Space` - activate buttons, links, checkboxes
- `Arrow keys` - navigate composite widgets (menus, radio groups, tabs, date pickers)
- `Escape` - close modals, dropdowns, tooltips

**Verify during keyboard testing:**
- [ ] Every interactive element is reachable - nothing is mouse-only
- [ ] Visible focus indicator on every focused element - `outline: none`
      globally with no replacement is a hard WCAG 2.4.7 (Level AA) failure
- [ ] Tab order matches logical visual/reading order - CSS reordering
      (`order`, `flex`, `grid`) can visually reorder while DOM order
      (keyboard navigation) stays original; verify they match
- [ ] No keyboard traps - cannot get stuck inside a modal/widget with no way out
      (WCAG 2.1.2 - Level A, the most critical level)
- [ ] Modals trap focus *within* themselves when open, return focus to trigger on close
- [ ] Skip link present - first focusable element on every page should be
      "Skip to main content", visible on focus, hidden otherwise:

```css
.skip-link {
  position: absolute;
  left: -9999px;
}
.skip-link:focus {
  left: 0;
  top: 0;
}
```

**Custom component keyboard patterns** - follow WAI-ARIA Authoring Practices
Guide (APG) for complex widgets. Don't invent new conventions:
- Tabs → Tab to reach tablist, arrow keys to switch between tabs
- Accordion → Enter/Space to expand/collapse each panel
- Dropdown/combobox → arrow keys to navigate, Enter to select, Escape to close
- Dialogs/modals → Escape closes, focus is trapped inside

### 11.4: Screen reader testing (manual, real software - not emulation)

Run critical user flows (signup, login, checkout, core product actions) on
at least one real screen reader before shipping.

**Primary test targets:**
- **NVDA + Firefox** (Windows, free) - most widely used globally, the standard Windows test
- **VoiceOver + Safari** (macOS/iOS, built-in) - mandatory for iOS; it's
  effectively the only iOS screen reader worth targeting
- **JAWS + Chrome** (Windows, paid) - relevant for B2B/enterprise products

**What to listen for:**
- Every image announced with its alt text; decorative images announce nothing (`alt=""`)
- Every form input announced with its label when focused - a visual label
  with no programmatic association is invisible to screen readers
- Error messages announced when they appear - use `role="alert"` or
  `aria-live="polite"` on error containers
- Heading structure logical and navigable - screen reader users navigate by headings;
  `h1→h2→h3` hierarchy with no skipped levels
- Buttons announced as buttons, links as links - a `<div>` styled as a button
  with only a click handler is NOT announced as a button

### 11.5: ARIA - fill semantic gaps, don't replace HTML

**First rule of ARIA: if a native HTML element provides the semantics, use it.**
`<button>` beats `<div role="button">`. Native HTML is more reliable, requires
less code, and is automatically keyboard-accessible.

Use ARIA when native HTML genuinely can't express the relationship:

```html
<!-- Dynamic content announcements -->
<div role="alert">Your session will expire in 2 minutes.</div>
<div aria-live="polite" aria-atomic="true">3 items in cart</div>

<!-- Expanding/collapsing state -->
<button aria-expanded="false" aria-controls="panel-1">Section title</button>
<div id="panel-1" hidden>...</div>

<!-- Current page in navigation -->
<a href="/products" aria-current="page">Products</a>

<!-- Hiding decorative content from screen readers -->
<svg aria-hidden="true">...</svg>
```

**ARIA misuse is worse than no ARIA** - a wrong role or state introduces new
failures that scanners can't catch but screen reader users trip over immediately.
When unsure, use native HTML with no ARIA.

### 11.6: Color contrast (WCAG AA minimums - hard requirements)

| Text type | Minimum ratio |
|---|---|
| Normal text (< 18pt / < 14pt bold) | **4.5:1** |
| Large text (≥ 18pt / ≥ 14pt bold) | **3:1** |
| UI components and graphical objects | **3:1** |
| Decorative / logotype text | No requirement |

Verify with: WebAIM Contrast Checker, Figma's built-in contrast checker, or
Chrome DevTools (click a color value → contrast ratio appears). Never rely
on visual judgment - human perception of contrast is unreliable.

**Color is never the only means of conveying information** - an error state
indicated only by turning a field red is inaccessible to ~8% of men, ~0.5%
of women globally. Always pair color with a secondary signal: icon, error
message text, border-style change.

### 11.7: Forms (highest-density accessibility failure zone per element)

```html
<!-- CORRECT: explicitly associated label -->
<label for="email">Email address</label>
<input id="email" type="email" aria-describedby="email-hint" />
<div id="email-hint">We'll send your order confirmation here</div>

<!-- WRONG: placeholder is not a label -->
<input type="email" placeholder="Email address" />
<!-- disappears on input, lower contrast, not reliably announced as label -->

<!-- Error state - announced automatically via role="alert" -->
<div role="alert" id="email-error">
  Please enter a valid email address.
</div>
<input aria-invalid="true" aria-describedby="email-error" />
```

- Every input needs a **programmatically associated label** - `for`/`id`
  pairing, `aria-label`, or `aria-labelledby`. Visual label with no association
  = invisible to screen readers.
- **Never use placeholder as the only label** - it disappears, has lower
  contrast requirements, and isn't reliably announced.
- Error messages must be associated with the input (`aria-describedby`) AND
  auto-announced when they appear (`role="alert"` or `aria-live`).
- Required fields: use the native `required` attribute + a visual indicator.

### 11.8: Responsive/zoom accessibility

- Content reflows at **320px viewport width** without horizontal scrolling
  (WCAG 1.4.10)
- Text readable when **zoomed to 200%** in browser (WCAG 1.4.4) - direct
  argument for `rem`/`em` sizing over `px`
- `prefers-reduced-motion` respected - already defined in Parts 5 and 10 of
  this file; vestibular disorders make heavy animation physically uncomfortable,
  not just aesthetically unpreferred

### 11.9: Pre-ship accessibility checklist

**Automated (CI, every push):**
- [ ] axe-core passes with zero violations on critical page types

**Manual keyboard (every interactive page/flow):**
- [ ] Tab through entire flow - every element reachable, visible focus indicator present
- [ ] No keyboard traps anywhere
- [ ] Modals trap focus in, return focus to trigger on close
- [ ] Skip-to-main-content link present and functional
- [ ] Custom widgets follow WAI-ARIA APG keyboard patterns

**Screen reader (critical flows - signup, login, checkout):**
- [ ] All images announced with appropriate alt text
- [ ] All form inputs announced with their labels when focused
- [ ] Error messages announced when they appear
- [ ] Heading hierarchy navigable, no skipped levels
- [ ] Buttons/links correctly announced as their semantic type

**Visual:**
- [ ] All text meets contrast minimums (4.5:1 body, 3:1 large)
- [ ] Color never the only means of conveying information
- [ ] Content reflows at 320px without horizontal scroll
- [ ] Text readable at 200% zoom
- [ ] `prefers-reduced-motion` respected
