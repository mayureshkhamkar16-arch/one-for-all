---
name: talking-head-reel-edit
description: Edits talking-head footage into a tight vertical reel with silence removal, punch-in cuts, word-level captions, B-roll and loudness-correct export.
category: media
triggers: [talking head, reel edit, cut silences, jump cut, edit selfie video, podcast clip, punch in zoom, remove dead air]
agents: [motion-master, creative-studio]
---
# Talking-head reel edit

Raw camera or phone footage of a person speaking turned into a fast, captioned 9:16 reel that keeps attention without looking chopped.

## When to use
- Creator, founder or expert videos shot on a phone or webcam.
- Clipping highlights from podcasts, interviews or webinars.
- Footage has long pauses, retakes and filler words.
- A daily or weekly short-form routine needs a repeatable edit.

## Steps
1. Normalize the source: convert VFR phone footage to CFR 30 fps (`-fps_mode cfr -r 30`), keep audio 48 kHz.
2. Find silences: `ffmpeg -i in.mp4 -af silencedetect=noise=-35dB:d=0.35 -f null - 2> sil.log`; parse `silence_start` and `silence_end`. Keep 0.08 to 0.15 s of padding on each side of speech so words are not clipped.
3. Transcribe with faster-whisper (`word_timestamps=True`) and remove retakes and filler (um, uh, repeated starts) by deleting their word ranges; review every cut by ear.
4. Build the cut list as data (start, end per kept segment) and render with the `trim`/`atrim` plus `concat` filters, or export as an EDL for an NLE.
5. Reframe to 1080 by 1920: crop around the face with eyes at about one third from the top; if the subject moves, keyframe the crop or use face tracking, smoothing motion over 10 or more frames.
6. Hide jump cuts: alternate framing between 100 percent and 110 to 120 percent punch-in on cut points, or cover with B-roll, screenshots or graphics.
7. Captions: 1 to 4 words per caption with the active word highlighted, 64 to 90 px bold, placed above the bottom 400 px UI zone and below the face.
8. Add B-roll or on-screen visuals at least every 5 to 8 s for claims, numbers and examples; licence each clip.
9. Audio: high-pass 80 Hz, light denoise, compression, music bed ducked under voice; master to -14 LUFS, true peak -1 dBTP.
10. Hook check: the first sentence must state the payoff; move the best line to the start if needed.

## Checks (done when)
- No clipped word starts or ends on a headphone review.
- Eyes stay in the upper third and the face is never under platform UI.
- Captions match spoken words exactly, including names and numbers.
- No visual stays static for more than about 8 s.
- Export passes spec (1080 by 1920, 30 fps, yuv420p, faststart) and loudness check.

## Pitfalls
- Cutting every breath makes speech robotic; keep natural micro-pauses.
- Punching in on low-resolution footage looks soft; shoot 4K or limit zoom to 110 percent.
- Auto-reframe jitter; smooth the crop path.
- Captions over the mouth or chin distract; place them in a consistent band.
- Removing context while cutting filler can change meaning; re-watch the cut for accuracy.
