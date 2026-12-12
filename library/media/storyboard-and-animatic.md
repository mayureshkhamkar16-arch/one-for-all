---
name: storyboard-and-animatic
description: Turns a script into a numbered storyboard, shot list and timed animatic with temp audio, so the edit is locked before any expensive production.
category: media
triggers: [storyboard, animatic, shot list, beat sheet, plan a video, previs, scene breakdown]
agents: [motion-master, creative-studio, plan-critic]
---
# Storyboard and animatic

A timed preview of the whole video, built from rough frames and scratch audio, that the team approves before animation or filming begins.

## When to use
- Any video longer than 15 s or with more than one person working on it.
- Client or stakeholder sign-off is needed before production spend.
- Timing must be proven against a voiceover or music edit.
- Converting a script into work items for animators or a code renderer.

## Steps
1. Beat sheet: split the script into beats (one idea or action each) with target duration from VO pace (about 2.5 words per second) or music bars.
2. Shot list table: shot id (`S03`), beat, duration in frames, framing (wide, medium, close, screen, graphic), on-screen text, motion pattern, transition in, sound cue, assets needed and their licence status.
3. Thumbnails first: draw or block every shot at thumbnail size in the delivery aspect ratio (16:9, 1:1 or 9:16) with safe-zone guides. Composition and eye-trace matter more than polish.
4. Mark motion on frames: arrows for movement, camera moves, and the frame where the key action lands.
5. Record scratch VO (phone quality is fine) or cut temp music to length; lock duration to this.
6. Build the animatic: export each frame as a PNG, then an ffmpeg concat list with durations:
   ```
   file 'S01.png'
   duration 2.4
   file 'S02.png'
   duration 1.6
   file 'S02.png'
   ```
   `ffmpeg -f concat -safe 0 -i boards.txt -i scratch_vo.wav -vf fps=30,format=yuv420p -c:v libx264 -c:a aac -shortest animatic.mp4` (repeat the last file line so its duration is honoured).
7. Burn shot ids and timecode on the animatic for review: `drawtext=text='%{pts\:hms}'` plus a per-shot label.
8. Review at 1x speed, collect notes per shot id, revise, and version (`animatic_v03`). Lock when the run time and order are approved.
9. Hand off: shot list becomes the task list; frame counts become composition durations in code.

## Checks (done when)
- Every script line maps to at least one shot id.
- Animatic total duration is within 5 percent of the target length.
- Stakeholders signed off on a named animatic version.
- Each shot lists its assets with licence status (owned, licensed, to source).
- Text-heavy shots respect safe zones in the delivery aspect ratio.

## Pitfalls
- Polishing boards before timing is proven; stay rough until the animatic is approved.
- Boarding in 16:9 then delivering 9:16; board in the primary delivery ratio.
- Skipping scratch audio makes timing guesswork.
- Changing the script after lock without re-timing the animatic.
