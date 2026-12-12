---
name: podcast-production
description: Produces audio and video podcasts from remote recording through editing, mastering to loudness targets, metadata, RSS publishing and clip repurposing.
category: media
triggers: [podcast, record podcast, podcast editing, podcast loudness, rss feed, video podcast, remote interview recording]
agents: [motion-master, creative-studio]
---
# Podcast production

Episodes that sound consistent, meet directory requirements and are easy to repurpose into clips and transcripts.

## When to use
- Launching or running an interview or solo podcast.
- Remote guests with variable mics and internet.
- Publishing both audio feeds and a video version.
- Building a repeatable weekly production checklist.

## Steps
1. Consent first: send guests a release covering recording, editing, publication formats, clips and AI-assisted processing; get it signed before recording.
2. Record each person locally (double-ender) at 48 kHz, 24-bit WAV, using a remote studio service that uploads local tracks, or have guests record locally as backup. Video: 1080p or 4K at a fixed frame rate, per-person tracks.
3. Mic basics: dynamic mic 5 to 10 cm from the mouth in untreated rooms, headphones on all participants, test 30 s before starting, clap or count for sync.
4. Edit: sync tracks on the clap, remove crosstalk and long pauses, cut tangents, keep natural flow. Edit with transcript-based tools if available but review by ear.
5. Process per voice: high-pass 80 Hz, denoise lightly, EQ, de-ess, compress 2:1 to 4:1, then level voices against each other before the master.
6. Master: -16 LUFS integrated for stereo is a common podcast target (around -19 for mono), true peak -1 dBTP; two-pass `loudnorm=I=-16:TP=-1:LRA=11` with measured values.
7. Export: MP3 at 128 kbps or higher for stereo (or 96 kbps mono), 44.1 or 48 kHz consistently; ID3 tags for title, show, episode number and artwork. Keep the WAV master.
8. Artwork: square, at least 1400 by 1400 and ideally 3000 by 3000, RGB JPG or PNG, legible at small sizes.
9. Publish via a host that generates the RSS feed: episode title, description with links and credits, explicit flag, episode and season numbers, transcript where supported, chapters if used.
10. Repurpose: transcribe with faster-whisper, pick 3 to 5 clips of 30 to 90 s, edit as vertical talking-head reels with captions, and publish a full video version to YouTube with chapters.

## Checks (done when)
- Signed releases exist for every guest.
- Master measures within 1 LU of the target and true peak at or below -1 dBTP.
- Voices are level with each other (no listener volume riding).
- Feed validates in a podcast feed validator and the episode appears in major directories.
- Music and SFX (intro, outro, stingers) are licensed for podcast distribution and logged.

## Pitfalls
- Recording only the call audio; internet dropouts are unrecoverable.
- Different sample rates between tracks cause drift; set 48 kHz everywhere.
- Over-compression makes voices fatiguing; listen at normal volume for 5 minutes.
- Using music licensed for video only; podcast distribution may need separate terms.
- Publishing clips of guests that change the meaning of their words.
