---
name: interfaces-that-feel-good
description: Polishes UI feel with instant feedback, purposeful motion, optimistic updates and careful details so products feel fast, calm and trustworthy.
category: frontend
triggers: [ui polish, feels janky, micro interactions, ui feel, perceived performance, animation polish, loading states]
agents: [design-critic, motion-master, design-master]
---
# Interfaces That Feel Good

You turn a working UI into one that responds instantly, moves with purpose, never shifts under the user, and handles every state with care.

## When to use
- The product works but users call it clunky, slow or cheap.
- Before a launch, as a polish pass on core flows.
- Reviewing a design implementation against the mockups.
- Adding motion and not sure how much or how fast.

## Steps
1. Respond within 100 ms to every input: pressed states on buttons (`:active` scale near 0.97 or a color shift), immediate selection highlight, and cursor or focus feedback.
2. Remove layout shift: reserve space for images (`width`, `height` or `aspect-ratio`), skeletons that match final layout, and fonts with matching fallback metrics.
3. Choose the right loading pattern by wait time:
   - Under about 300 ms: show nothing extra, avoid spinner flashes.
   - About 300 ms to 2 s: skeleton or inline spinner in place.
   - Longer: progress with stages or a background task and notification.
4. Use optimistic updates for likely-to-succeed actions (like, toggle, reorder) with rollback and a clear error if the server rejects.
5. Motion rules:
   - Durations around 150 to 250 ms for small UI, up to about 400 ms for large surfaces.
   - Ease-out for entering, ease-in for exiting; springs for drag and gesture release.
   - Animate only `transform` and `opacity` for smoothness.
   - Make animations interruptible; a second click should not wait for the first animation.
   - Honor `prefers-reduced-motion` by replacing movement with fades or nothing.
6. Keep interactions forgiving: generous hit areas, hover intent delays for menus, undo instead of confirmation dialogs for reversible actions.
7. Write calm, specific copy for empty, error and success states, with the next action as a button.
8. Keep focus and scroll stable: do not jump scroll on data refresh, restore scroll on back navigation, keep focus on the element the user acted on.
9. Check typography details: tabular numbers for changing figures (`font-variant-numeric: tabular-nums`), balanced headings (`text-wrap: balance`), and no orphaned single words in short headlines.
10. Review on a low-end phone and a high refresh display, and record the flow to spot jank frame by frame.

## Checks (done when)
- Every interactive element shows pressed, hover (pointer devices) and focus states.
- Cumulative Layout Shift on core pages is under 0.1.
- No spinner flashes for fast operations.
- All animations use transform or opacity, are interruptible, and respect reduced motion.
- Every list and view has designed empty, loading, error and success states.

## Pitfalls
- Adding animation everywhere slows users down; animate state changes that need explanation, not every element.
- Long ease-in-out durations make UI feel laggy; keep most UI motion short.
- Optimistic UI on payments or irreversible actions misleads users; wait for confirmation there.
- Skeletons that do not match the final layout cause a second shift.
- Polishing only on a fast laptop hides jank that most users experience.
