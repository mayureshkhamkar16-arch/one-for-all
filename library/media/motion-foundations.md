---
name: motion-foundations
description: Applies core motion design rules for video, covering easing, timing in frames, spacing, hierarchy and readability, before any animation is keyed.
category: media
triggers: [motion design basics, easing, animation timing, how long should animation be, motion principles, ease curves, frame timing]
agents: [motion-master, design-master]
---
# Motion foundations

A shared vocabulary of easing, durations and spacing so every animated piece reads clearly and feels intentional.

## When to use
- Starting any motion graphics, explainer or promo before choosing a tool.
- Motion feels floaty, robotic or rushed and you need a reason why.
- Setting motion tokens for a team or brand.
- Reviewing someone else's animation with objective criteria.

## Steps
1. Pick the frame rate first and think in frames: 30 fps for social and UI explainers, 24 for filmic pieces, 60 only for screen-recording heavy or gaming content. Never mix rates inside one edit.
2. Use duration bands at 30 fps: micro (icon, tick) 4 to 8 frames; small element in or out 8 to 14; panel or card move 14 to 22; full-screen transition 18 to 30; camera move 30 to 60. Scale with distance travelled, not with importance.
3. Choose easing by intent:
   - Enter: ease-out, for example `cubic-bezier(0.16, 1, 0.3, 1)`; things arrive fast and settle.
   - Exit: ease-in, for example `cubic-bezier(0.7, 0, 0.84, 0)`, and shorter than the enter (about 70 percent).
   - Move on screen: ease-in-out, for example `cubic-bezier(0.65, 0, 0.35, 1)`.
   - Physical or playful: a spring (high damping for UI, lower for characters). Linear only for constant motion such as tickers, rotation loops and progress bars.
4. Space keyframes, do not just time them: check the spacing chart (positions per frame). Even spacing reads mechanical; clustered spacing near the ends reads natural.
5. Establish hierarchy: one primary motion at a time, secondaries 2 to 6 frames behind, tertiary elements may not animate at all.
6. Respect reading time: hold any text on screen for at least 0.4 s per word plus 0.5 s, minimum 1.5 s; never animate text while the viewer must read it.
7. Anticipate and follow through sparingly: a 2 to 4 frame wind-up before a big move, 3 to 6 frames of overshoot settle after.
8. Write the result as tokens (`dur.sm = 10f`, `ease.enter = ...`) that the renderer consumes, so every tool uses the same numbers.

## Checks (done when)
- Every animation uses a named token for duration and easing; no ad hoc values.
- No two primary elements start on the same frame unless deliberately grouped.
- Text holds meet the reading-time rule on a stopwatch pass at 1x speed.
- A muted playback on a phone at arm's length is understandable.
- The piece still works with motion halved (no meaning carried only by animation).

## Pitfalls
- Linear easing on position makes everything look like a slideshow; reserve it for constant motion.
- Long durations to look premium make content feel slow; cut by 20 percent and compare.
- Overshoot on every element creates jelly; use it on one hero element per beat.
- Easing curves copied from web UI may be too short for video viewed passively; test at 1x, not scrubbing.
- Animating many properties at once (scale, rotate, blur, color) hides the main idea; animate one or two.
