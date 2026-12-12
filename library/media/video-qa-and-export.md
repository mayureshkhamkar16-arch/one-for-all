---
name: video-qa-and-export
description: Runs final quality checks on a video before delivery, covering specs, loudness, sync, black or frozen frames, captions, safe zones, licences and checksums.
category: media
triggers: [video qa, final check video, export settings, delivery check, quality control video, before publishing video, video spec check]
agents: [qa-perf-a11y-master, motion-master, qa-jury]
---
# Video QA and export

A repeatable pass that proves a video meets its delivery spec and has no technical, legal or accessibility defects before it ships.

## When to use
- Before uploading, sending to a client or publishing any video.
- After any re-render or re-encode of a delivered video.
- Automating QA in a render pipeline or CI job.
- Diagnosing playback problems reported by viewers.

## Steps
1. Write the spec per deliverable: container, codec, profile, resolution, fps, pixel format, color tags, bitrate range, audio codec and rate, loudness target, max file size, duration.
2. Export settings for web and social: `-c:v libx264 -profile:v high -pix_fmt yuv420p -crf 18 -movflags +faststart -c:a aac -b:a 192k -ar 48000`, Rec.709 tags, CFR.
3. Probe and compare against the spec:
   `ffprobe -v error -show_entries format=duration,size,bit_rate:stream=codec_name,profile,width,height,pix_fmt,r_frame_rate,sample_rate,channels -of json out.mp4`
4. Loudness: `ffmpeg -i out.mp4 -af ebur128=peak=true -f null -`; social -14 LUFS, podcasts about -16, EBU broadcast -23; true peak at or below -1 dBTP.
5. Defect scans (each with `-f null -`): `blackdetect=d=0.1:pix_th=0.10` (unexpected black), `freezedetect=n=-60dB:d=2` (stuck frames), `silencedetect=noise=-50dB:d=1` (dropouts); review every hit.
6. Frame integrity: `nb_frames` equals duration times fps; for deterministic renders compare `-f framemd5` against the approved render.
7. Watch the full video once at 1x with headphones and once muted on a phone: AV sync (lips and hits within 1 frame), typos, captions correct, no compression artifacts on gradients and text.
8. Safe zones: screenshot key frames with platform UI overlays for each vertical version.
9. Accessibility: captions present and accurate, on-screen text contrast at least 4.5:1, no flashing more than 3 times per second.
10. Legal: licence ledger complete for every asset, attributions present, required disclosures (sponsorship, AI-generated content) set.
11. Package: final file names with version and spec, `sha256sum` manifest, and a short QA report listing each check and result.

## Checks (done when)
- Every spec field matches ffprobe output.
- Loudness and true peak are within tolerance.
- All defect-scan hits are reviewed and either fixed or intentional.
- Watch-through passes on desktop and phone with no open notes.
- Licence ledger, disclosures and checksum manifest are delivered with the file.

## Pitfalls
- Checking the project file instead of the exported file; QA the exact bytes you ship.
- Re-encoding after QA without re-checking.
- Only listening on studio monitors; phone speakers reveal masked VO.
- Ignoring `faststart`; web players must download the whole file before playback.
- Flashing transitions can trigger photosensitive viewers; test strobes against the flash threshold.
