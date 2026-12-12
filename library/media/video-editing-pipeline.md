---
name: video-editing-pipeline
description: Runs an end-to-end video post pipeline from ingest and proxies through edit, color, mix and masters, with naming, versioning and archive rules.
category: media
triggers: [editing workflow, post production, proxy workflow, ingest footage, conform, edit pipeline, video project structure]
agents: [motion-master, devops-master]
---
# Video editing pipeline

A repeatable post-production flow that takes raw media to approved masters without lost files, sync drift or version confusion.

## When to use
- Any project with more than a few clips, several editors or repeat deliverables.
- Mixed sources (phones, cameras, screen recordings) with different frame rates.
- Editing on a laptop with heavy camera originals.
- You need an audit trail of what was delivered and from which sources.

## Steps
1. Folder skeleton per project: `01_source/`, `02_proxies/`, `03_audio/`, `04_graphics/`, `05_project/`, `06_exports/`, `07_delivery/`, `licences.csv`. Never rename files inside `01_source`.
2. Ingest: copy cards with checksum verification (for example `rsync -c` or a hashing offload tool), keep two copies before formatting media. Log camera, date, scene in a sheet.
3. Probe everything: `ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,avg_frame_rate,pix_fmt -of csv=p=0 clip.mov`. If `r_frame_rate` and `avg_frame_rate` differ, the clip is variable frame rate (common on phones and screen recorders).
4. Normalize VFR to CFR before editing: `ffmpeg -i in.mp4 -fps_mode cfr -r 30 -c:v libx264 -crf 16 -c:a aac -b:a 256k cfr.mp4`.
5. Proxies: `ffmpeg -i clip.mov -vf scale=-2:540 -c:v prores_ks -profile:v 0 -c:a pcm_s16le proxy.mov` (or H.264 all-intra with `-g 1`). Keep identical names and timecode so the NLE relinks.
6. Edit to a locked timeline frame rate and resolution. Use string-out, assembly, rough, fine, lock as named versions: `project_v03_fine.drp` or similar, never "final".
7. Interchange: export EDL, FCPXML or OpenTimelineIO for color or audio handoff; include handles of 12 to 24 frames.
8. Color in Rec.709 for web delivery; set output tags. Conform to originals before color, never grade proxies.
9. Audio: dialog, music, effects on separate stems; mix to -14 LUFS for social, -14 to -16 for YouTube, -23 LUFS for EBU R128 broadcast, true peak -1 dBTP.
10. Export a mezzanine master (ProRes 422 HQ or high-bitrate intra) plus delivery encodes (`libx264 -pix_fmt yuv420p -movflags +faststart`). Name them `title_v07_1080x1920_30p_2026-12-12.mp4`.
11. Archive: project file, source, graphics, audio stems, licences, masters; write a `MANIFEST.sha256` with `sha256sum`.

## Checks (done when)
- All timeline clips are CFR at the project rate; no sync drift over the longest clip.
- Proxies relink to originals with zero offline clips.
- Delivery files match the spec sheet via ffprobe (codec, size, fps, pix_fmt, audio rate).
- `licences.csv` covers every third-party asset in the timeline.
- Archive manifest verifies with `sha256sum -c MANIFEST.sha256`.

## Pitfalls
- Editing VFR phone footage directly causes audio drift; convert first.
- Exporting from proxies by accident; check the export resolution and bitrate before sending.
- Version names like `final_final2` lose history; use monotonic version numbers.
- Grading before picture lock wastes days; lock first.
- Deleting source after export; keep originals until the client signs off and archive is verified.
