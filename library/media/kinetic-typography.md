---
name: kinetic-typography
description: Designs and builds kinetic typography sequences with word-level timing, readable type sizes and safe zones, synced to voiceover or music.
category: media
triggers: [kinetic typography, animated text, text animation video, lyric video, word by word, typography motion, quote video]
agents: [motion-master, creative-studio]
---
# Kinetic typography

Type that moves to the rhythm of speech or music while staying readable on a phone at first watch.

## When to use
- Quote videos, lyric videos, manifesto or launch text films.
- Talking points that need emphasis without footage.
- Captions that are the visual centerpiece rather than an accessibility layer.
- Brand reels where type is the main graphic element.

## Steps
1. Get word timings: transcribe VO with faster-whisper using `word_timestamps=True` and correct the transcript by hand. For songs, tap timings against the track or align with lyrics manually.
2. Chunk into phrases of 1 to 4 words per screen; break at natural pauses, never between article and noun. One idea per screen.
3. Pick at most two families (one display, one text), with licences that allow video embedding. Check the font licence explicitly; some desktop licences exclude video or broadcast.
4. Size for phones: on a 1080 by 1920 frame, emphasis words 120 to 200 px, supporting words 64 to 96 px, nothing under 48 px. Keep line length under 16 characters for the hero line.
5. Keep text inside the 9:16 safe zone: out of the top 250 px, the bottom 400 px and the right 160 px. Center of mass slightly above the middle.
6. Animate per word or per character: entrance 6 to 10 frames ease-out, stagger 1 to 2 frames per character or 3 to 5 frames per word; the word should be fully legible on the frame it is spoken.
7. Emphasis vocabulary (pick 3 and reuse): scale punch (1.15 to 1.0 over 6 frames), color swap to accent, weight change, underline draw, shake of 2 to 4 px for 4 frames. Reserve the accent color for the single key word per phrase.
8. Exits are faster than entrances, or use a cut on the next phrase for pace.
9. In code, split text into spans and drive each from frame math (Remotion `interpolate` per word index, GSAP `SplitText` timelines seeked by time, or canvas glyph layout). Measure text with real font metrics after fonts load.
10. Add subtle sound: soft ticks or whooshes on key words only, mixed 18 dB or more below VO.

## Checks (done when)
- Every spoken word is on screen no later than the frame it is heard.
- No phrase is on screen for less than 0.6 s unless it is a deliberate rapid-fire burst.
- Text passes a contrast check of at least 4.5:1 against its background area.
- All type is inside safe zones on a TikTok, Reels and Shorts overlay check.
- Font licence rows include the licence type and allowed media.

## Pitfalls
- Per-letter animation on long sentences is unreadable; use it for hero words only.
- Kerning breaks when characters are split into separate elements; position from the shaped text run, not from per-char widths.
- Too many emphasis styles dilute meaning; one accent per phrase.
- Text fully centered vertically collides with platform captions and buttons; test with overlays.
