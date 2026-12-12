---
name: motion-advanced-choreography
description: Choreographs complex multi-element motion with overlap, eye-trace, timing charts and beat-synced cues for premium motion graphics and launch films.
category: media
triggers: [choreography, overlapping action, beat sync, eye trace, timing chart, complex animation, music sync animation, premium motion]
agents: [motion-master, design-critic]
---
# Advanced motion choreography

Many elements moving as one directed sequence, timed to music and guided by where the viewer's eye is at every frame.

## When to use
- Launch films, brand reels and title sequences with dense layered motion.
- A sequence looks busy and the viewer does not know where to look.
- Animation must hit musical beats or a VO rhythm exactly.
- Handing a complex sequence to several animators who must stay in sync.

## Steps
1. Get the tempo grid: detect beats with librosa (`tempo, beats = librosa.beat.beat_track(y=y, sr=sr)`; `times = librosa.frames_to_time(beats, sr=sr)`) or read BPM from the music licence sheet. Convert to frames: `frame = round(time * fps)`. Correct the beat list by ear; detectors drift on soft intros.
2. Write a timing chart (exposure sheet) as a table: frame, beat number, lead element, followers, camera, sound cue. This is the single source of truth for every animator and for code.
3. Plan eye-trace: mark where attention is at each beat on a 3 by 3 grid. Each new primary action starts where the eye already is, or is preceded by a lead (a line, a moving shape) that carries the eye there over 6 to 10 frames.
4. Lead and follow: one leader per beat; followers offset 2 to 6 frames and travel shorter distances. Overlapping action (parts settling after the main body stops) adds 3 to 8 frames of tail.
5. Use the beat hierarchy: big moves on downbeats (beat 1 of a bar), secondary moves on beats 2 to 4, texture on off-beats. Hit cuts 1 to 2 frames before the beat; perception lags slightly.
6. Vary rhythm: alternate dense passages (4 to 8 actions per bar) with breathing holds of a full bar. Constant density reads as noise.
7. Camera as a character: plan one continuous camera path per section with ease-in-out; layers move with parallax; avoid camera moves during dense text.
8. Implement from the chart: in code store cues as data (`[{ frame: 96, id: 'logo', action: 'settle' }]`) and derive everything from frame, so retiming means editing one table.
9. Review in passes: silhouette pass (flat colors, is the action readable), timing pass (with music), detail pass (secondary motion, blur, grain).

## Checks (done when)
- Every primary action appears in the timing chart with frame and beat.
- A blind viewer test can say where they looked at each beat and it matches the eye-trace plan.
- Downbeat hits are within 1 frame of the beat grid at the delivery frame rate.
- No section exceeds 8 simultaneous moving elements.
- Retiming one cue in the data table updates the render without other edits.

## Pitfalls
- Syncing everything to every beat feels mechanical; pick the accents and let the rest breathe.
- Beat detection on the wrong track version (edit, radio cut) breaks sync; lock the music edit first.
- Variable frame rate previews hide sync errors; review only constant frame rate renders.
- Motion blur on everything muddies readability; apply it to fast transits only.
