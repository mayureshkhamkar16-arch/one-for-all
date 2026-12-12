---
name: ffmpeg-recipes
description: Provides verified ffmpeg and ffprobe commands for encoding, cropping, loudness, concatenation, overlays, subtitles and QA in video production work.
category: media
triggers: [ffmpeg, ffmpeg command, convert video, compress video, crop to vertical, normalize audio, concat videos, burn subtitles]
agents: [motion-master, speed-engineer]
---
# ffmpeg recipes

Copy-ready ffmpeg commands for the operations video pipelines repeat every day, with the flags that matter explained.

## When to use
- Encoding a delivery file for web or social.
- Reframing, trimming, joining, overlaying or adding audio and subtitles.
- Measuring loudness, black frames, freezes or silence for QA.
- Scripting batch jobs in CI or a render farm.

## Steps
1. Delivery encode (social and web):
   `ffmpeg -i in.mov -c:v libx264 -preset slow -crf 18 -profile:v high -pix_fmt yuv420p -g 60 -bf 2 -c:a aac -b:a 192k -ar 48000 -movflags +faststart out.mp4`
   Add `-colorspace bt709 -color_primaries bt709 -color_trc bt709` to tag Rec.709.
2. Fast accurate trim: `ffmpeg -ss 00:01:05 -i in.mp4 -t 30 -c:v libx264 -crf 18 -c:a aac clip.mp4`. Stream copy (`-c copy`) only cuts on keyframes.
3. 16:9 to 9:16 center crop: `-vf "crop=ih*9/16:ih,scale=1080:1920"`. Letterbox instead: `-vf "scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2:color=black"`.
4. Image sequence to video: `ffmpeg -framerate 30 -i frames/%05d.png -c:v libx264 -pix_fmt yuv420p -crf 16 seq.mp4`.
5. Concatenate same-codec files: write `list.txt` lines like `file 'a.mp4'`, then `ffmpeg -f concat -safe 0 -i list.txt -c copy joined.mp4`. Different codecs need the `concat` filter and a re-encode.
6. Crossfade two clips: `-filter_complex "[0:v][1:v]xfade=transition=fade:duration=0.5:offset=4.5[v];[0:a][1:a]acrossfade=d=0.5[a]" -map "[v]" -map "[a]"` (offset = first clip length minus duration).
7. Loudness, two-pass: pass 1 `ffmpeg -i in.mp4 -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null -`; pass 2 feed `measured_I`, `measured_TP`, `measured_LRA`, `measured_thresh`, `offset` back with `linear=true`.
8. Duck music under voice: `-filter_complex "[0:a]asplit=2[vo][key];[1:a][key]sidechaincompress=threshold=0.05:ratio=8:attack=20:release=300[m];[vo][m]amix=inputs=2:normalize=0[a]"` (input 0 is voice, input 1 is music).
9. Burn subtitles (needs libass): `-vf "subtitles=subs.srt:force_style='FontName=Inter,FontSize=16,Outline=2'"`. Soft subs in MP4: `-c:s mov_text`.
10. Overlay logo: `-filter_complex "overlay=W-w-40:40"`; picture-in-picture with `scale` first.
11. QA probes: `ffprobe -v error -show_entries stream=codec_name,width,height,pix_fmt,r_frame_rate -of json out.mp4`; `-af ebur128=peak=true`; `-vf blackdetect=d=0.1:pix_th=0.10`; `-vf freezedetect=n=-60dB:d=2`; `-af silencedetect=noise=-35dB:d=0.5`, all with `-f null -`.

## Checks (done when)
- Output plays in Safari, Chrome and on iOS and Android (yuv420p, even dimensions).
- `ffprobe` confirms codec, size, fps and audio 48 kHz.
- `moov` atom is at the front (`ffprobe -v trace` shows it early, or the file streams instantly).
- Loudness measured after encode is within 1 LU of target.

## Pitfalls
- `yuv444p` or 10-bit output from screen captures will not play on many phones; force `yuv420p`.
- Odd dimensions fail with libx264; use `scale=-2:1080` style expressions.
- `-ss` after `-i` decodes from the start (slow); put it before `-i` for speed.
- `amix` lowers levels by default; set `normalize=0` and control gain explicitly.
- Shell quoting of filtergraphs differs on Windows; keep complex graphs in a `-filter_complex_script` file.
