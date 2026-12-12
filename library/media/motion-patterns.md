---
name: motion-patterns
description: Supplies proven motion graphics patterns with exact timings, such as reveals, staggers, counters, callouts and transitions, ready to implement in any renderer.
category: media
triggers: [motion patterns, reveal animation, stagger, number counter, lower third, callout zoom, transition ideas, logo reveal]
agents: [motion-master, creative-studio]
---
# Motion patterns

A catalogue of reusable moves with numbers attached, so a beat sheet can be turned into animation without reinventing each move.

## When to use
- Turning a storyboard beat into a concrete animation spec.
- Building a component library in Remotion, Manim, After Effects or a canvas engine.
- Keeping a series of videos consistent across editors.
- You need a fast default that looks professional.

## Steps
1. Mask wipe reveal: text or image revealed by a rectangle mask moving along its reading direction, 12 to 18 frames, ease-out; the content itself drifts 8 to 16 px in the same direction for depth.
2. Staggered list: items enter with 3 to 5 frame offsets, each 10 to 14 frames, translate 24 px plus opacity 0 to 1. Cap the total stagger at about 20 frames; beyond 6 items, group them.
3. Number counter: interpolate the value with ease-out over 20 to 40 frames, round per frame, render with tabular figures (`font-variant-numeric: tabular-nums` or a monospaced digit font) so width does not jitter. Land the final value 6 frames before the VO says it.
4. Callout zoom (UI demos): scale the frame 1.0 to 1.6 to 2.2 around the target over 18 to 24 frames ease-in-out, hold, then return. Add a highlight ring that draws on 4 frames after the zoom settles.
5. Lower third: bar wipes in 10 frames, name text follows 3 frames later, title 3 frames after that; hold at least 3 s; exit in reverse at 70 percent of enter duration.
6. Shape morph: morph only between paths with matched point counts and winding; otherwise crossfade with a scale overlap of 6 frames.
7. Match cut: end shot A on a shape, position or color that begins shot B; align the matching element to the same screen coordinates within 20 px.
8. Logo resolve: elements converge over 20 to 30 frames, a single overshoot on the mark, wordmark fades in 6 frames later, hold 1.5 to 2 s, a sound accent on the settle frame.
9. Transitions: hard cut is the default; push or slide 10 to 14 frames for sequence changes; whip with motion blur for energy; dip to color 8 frames for chapter changes. Limit the video to 2 transition types.
10. Parallax: foreground moves 1.0x, mid 0.6x, background 0.3x of camera travel; never above 3 layers in explainer work.

## Checks (done when)
- Each beat in the storyboard maps to one named pattern with its frame values.
- Counters land on the exact final number and do not shift horizontally.
- No more than two transition types appear in the finished cut.
- Zoomed UI stays sharp (source captured at least at 2x the zoom factor or vector).
- Sound accents line up with settle frames within 1 frame.

## Pitfalls
- Staggering everything makes the viewer wait; stagger only lists and grouped siblings.
- Zooming a 1080p screen capture to 2x makes it soft; record at higher resolution or scale the browser.
- Morphing unmatched paths creates tangles; check point counts first.
- Using flashy transitions to hide weak structure; fix the story, then use cuts.
