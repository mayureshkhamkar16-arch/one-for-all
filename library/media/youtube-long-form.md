---
name: youtube-long-form
description: Plans, edits and uploads long-form YouTube videos with a retention-driven structure, chapters, captions, thumbnails and correct upload encoding.
category: media
triggers: [youtube video, long form youtube, youtube upload, chapters, retention, youtube encoding settings, end screen]
agents: [motion-master, seo-playbook, growth-master]
---
# YouTube long form

A 6 to 30 minute video structured for retention and packaged with title, thumbnail, chapters and captions that match what the video delivers.

## When to use
- Tutorials, deep dives, reviews, documentaries and video essays.
- Converting a webinar or talk into a watchable upload.
- A channel has good impressions but low average view duration.
- Preparing an upload checklist for a team.

## Steps
1. Package first: write the title (under about 60 characters visible, hard limit 100) and thumbnail concept before scripting; the video must pay off that promise early.
2. Structure: hook in the first 15 to 30 s (state the payoff, show proof), quick context, then segments each opening with a mini-hook. Put the strongest material early, not saved for the end.
3. Edit for retention: cut dead air and repeats, change visual every 5 to 15 s (B-roll, graphic, zoom, screen capture), re-hook before likely drop points.
4. Chapters: timestamps in the description starting at `0:00`, at least 3 chapters, each at least 10 s, with clear names.
5. Master: 16:9 at 1920 by 1080 or 3840 by 2160, the native frame rate, H.264 `yuv420p` high bitrate (or ProRes), `+faststart`, AAC 48 kHz stereo. Uploading 4K can improve the encoded quality YouTube serves at 1080p. Audio about -14 LUFS integrated, true peak -1 dBTP.
6. Captions: upload a corrected SRT or VTT; add translated tracks for key markets.
7. Thumbnail: 1280 by 720, within the current upload size limit; prepare 2 to 3 variants if Test and compare is available on the channel.
8. Description: first 2 lines restate the value; links, sources and required attributions after; disclose sponsorships with the paid promotion setting; set altered or synthetic content disclosure when it applies.
9. End screen in the last 5 to 20 s pointing to one specific next video; leave the area clear of key visuals.
10. Review analytics at 48 hours and 28 days: click-through rate, average view duration, the retention graph dips; fix packaging or structure in the next video.

## Checks (done when)
- The title and thumbnail promise is delivered within the first minute.
- Chapters appear on the progress bar after publishing.
- Captions are corrected, not auto-generated only.
- Upload file passes ffprobe spec and loudness check.
- All music, footage and images are in the licence ledger with attributions in the description.

## Pitfalls
- Long intros, logo stings and "before we start" segments cause early drop-off.
- Clickbait that the video does not pay off hurts viewer satisfaction signals.
- Uploading a low-bitrate export; YouTube re-encodes, so start from the best master.
- Missing `0:00` first timestamp disables chapters.
- Changing many variables between videos makes analytics impossible to learn from.
