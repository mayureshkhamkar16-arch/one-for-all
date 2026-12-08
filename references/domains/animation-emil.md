# Animation reference: Emil Kowalski patterns

Load when the UI has motion. Sits alongside `references/06-motion-3d-sfx-playbook.md` and `references/domains/lenisap-bits.md`. Based on patterns from Emil Kowalski's work on Vercel, Sonner, Vaul, and the Linear app.

## Principles

1. **Snappy over smooth.** A 150 ms spring that lands feels faster than a 300 ms ease-in-out that sweeps.
2. **Motion follows the gesture.** When the user swipes, the UI moves with the finger first, settles after.
3. **One hero at a time.** One prominent element animates, everything else holds still or supports.
4. **Respect reduced motion.** Honour `prefers-reduced-motion` with a near-zero duration, never a jarring pop.
5. **Never animate what the user did not ask for.** No carousels, no attention grabbers, no autoplay transitions.
6. **Use the compositor.** Animate `transform` and `opacity`. Avoid `top`, `left`, `width`, `height`, `margin`, `filter`.

## Primitives and when to use them

| Primitive | Use when | Library |
| --- | --- | --- |
| Spring (stiffness 400, damping 30) | Snapping an element into position after a gesture | Framer Motion, React Spring |
| Spring (stiffness 1200, damping 60) | UI appearance (dialog, tooltip) | Framer Motion |
| Tween, ease 0.33, 1, 0.68, 1 | Non-gesture state change, 150 to 250 ms | GSAP, native CSS |
| Scale 0.96 to 1 with opacity 0 to 1 | Modal enter | Framer Motion |
| Y 8 to 0 with opacity 0 to 1 | Toast and dropdown enter | Framer Motion |
| CSS `@starting-style` plus `transition` | Zero-JS entrance when the element is new | native CSS |

Sonner-style toast: stack with 4 px gap, scale 0.9 for background entries, opacity gradient from 1 (front) to 0.6 (back), max visible 3. Dismiss by swipe or 4 seconds, whichever first.

Vaul-style drawer: handled by drag from the top of the sheet; resistance after 80% of the sheet height; velocity-based snap (if velocity exceeds 500 px/s, snap to the next anchor).

Linear-style page transition: 180 ms crossfade between route content, 240 ms slide for route change within the same section.

## Timings

- Tap feedback: 80 to 120 ms.
- Hover state: 120 to 180 ms.
- Toast enter: 200 ms, exit: 150 ms.
- Modal enter: 160 ms with scale, exit: 120 ms.
- Page transition within app: 200 to 280 ms.
- Full screen reveal: 400 to 550 ms, never more.

## Reduced motion

```css
@media (prefers-reduced-motion: reduce) {
  * {
    animation-duration: 0.01ms !important;
    transition-duration: 0.01ms !important;
  }
}
```

For Framer Motion:

```tsx
const shouldReduceMotion = useReducedMotion();
<motion.div animate={{ opacity: 1 }} transition={shouldReduceMotion ? { duration: 0 } : { type: "spring", stiffness: 400, damping: 30 }} />
```

## Common mistakes

- Using `animate` on `height` or `width` for accordions. Use `height: auto` with a wrapper measured by `useMeasure`, then animate the wrapper's transform, or use the native `details`/`summary` with `interpolate-size: allow-keywords`.
- Stacking many `transition-all` rules; they fight each other. Name the property.
- Using JS animation where CSS would do. CSS does not run on the main thread for `transform` and `opacity`.
- Using tween for drag-release; it feels wrong. Use a spring with the user's release velocity.
- Forgetting to cancel the animation when the user interrupts. Framer Motion handles this; raw CSS transitions need a `transitionend` canceller.

## Cross-reference

- Lenis smooth scroll and ScrollTrigger: `references/domains/lenisap-bits.md`.
- Motion for storytelling in video: `references/domains/motion-design-pro.md`.
- Performance gates: G3 and reduced-motion check in G4.
