---
name: captions-and-subtitles
description: Produces accurate captions and subtitles with faster-whisper, human correction, readable timing rules and correct SRT, VTT or burned-in delivery.
category: media
triggers: [captions, subtitles, srt, vtt, transcribe video, burn in captions, closed captions, whisper subtitles]
agents: [motion-master, qa-perf-a11y-master]
---
# Captions and subtitles

Captions that are word-accurate, well timed, readable on a phone and delivered in the format each platform expects.

## When to use
- Any social video (most views start muted) or any public video needing accessibility.
- Uploading sidecar captions to YouTube, Vimeo or a web player.
- Translating or localizing a video.
- Building animated word-highlight captions for reels.

## Steps
1. Extract clean audio: `ffmpeg -i in.mp4 -vn -ac 1 -ar 16000 -c:a pcm_s16le audio.wav`.
2. Transcribe with faster-whisper:
   ```python
   from faster_whisper import WhisperModel
   model = WhisperModel("large-v3", device="cuda", compute_type="float16")  # cpu: compute_type="int8"
   segments, info = model.transcribe("audio.wav", beam_size=5, word_timestamps=True, vad_filter=True)
   for s in segments:
       for w in s.words: print(w.start, w.end, w.word, w.probability)
   ```
   Pass `language=` when known and `initial_prompt=` with product names and jargon to improve spelling.
3. Human-correct the transcript: names, numbers, brand terms, punctuation. Flag words with low `probability` first. Accuracy target is 99 percent or better for published captions.
4. Segment into cues: at most 2 lines, about 42 characters per line, 1 to 7 s per cue, reading speed at or under about 17 to 20 characters per second, minimum gap of 2 frames between cues. Break lines at phrase boundaries.
5. Include meaningful non-speech info in brackets for closed captions: `[music]`, `[laughs]`, speaker labels when off screen.
6. Write formats: SRT (`HH:MM:SS,mmm`), WebVTT (`HH:MM:SS.mmm`, `WEBVTT` header). Convert with `ffmpeg -i subs.srt subs.vtt`.
7. Deliver: sidecar upload to YouTube for searchable captions; soft subs in MP4 with `-c:s mov_text -metadata:s:s:0 language=eng`; burn in for TikTok, Reels and Shorts with `subtitles=` (libass) or render styled captions in the motion tool.
8. Burned-in style for 9:16: 56 to 80 px bold sans, 2 to 4 px outline or a 70 percent opacity box, placed in the lower-middle band above the bottom 400 px UI zone; 1 to 4 words per caption for reels with the active word highlighted.
9. For translations, translate from the corrected source, then re-time to target-language reading speed; have a fluent reviewer check.

## Checks (done when)
- A full watch with sound shows no wrong words, names or numbers.
- No cue exceeds 2 lines, 42 characters per line or the reading-speed limit.
- Captions never cover faces, on-screen text or platform UI on an overlay check.
- SRT and VTT files validate (sequential indexes, no overlaps, correct timestamp separators).
- Burned captions match the final audio edit, not an earlier cut.

## Pitfalls
- Whisper hallucinates text in long silences or music; keep `vad_filter=True` and review gaps.
- Raw Whisper segments are too long for reading; always re-segment.
- Timing captions to a draft edit then recutting; caption only after picture lock.
- Pure white text without outline disappears on bright footage.
- Auto captions on platforms are not accessibility compliant; upload corrected files.
