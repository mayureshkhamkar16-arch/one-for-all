# FFmpeg Export Reference

## Remotion Render Commands

```bash
# Standard render (no audio)
npx remotion render src/index.ts MyScene out/video.mp4

# With specific props
npx remotion render src/index.ts MyScene out/video.mp4 --props='{"text":"Hello"}'

# Specific frame range
npx remotion render src/index.ts MyScene out/clip.mp4 --frames=0-90

# Higher quality (slower)
npx remotion render src/index.ts MyScene out/video.mp4 --jpeg-quality=95

# PNG sequence (for post-processing in external editors)
npx remotion render src/index.ts MyScene out/frames/ --image-format=png

# Parallel renders (faster on multi-core)
npx remotion render src/index.ts MyScene out/video.mp4 --concurrency=4
```

---

## Audio Merge

```bash
# Add background music to video
ffmpeg -i out/video.mp4 -i assets/music.mp3 \
  -filter_complex "[1:a]volume=0.15[bg]; [0:a][bg]amix=inputs=2" \
  -c:v copy out/video_with_music.mp4

# Add voiceover + background music
ffmpeg -i out/video.mp4 -i voiceover.mp3 -i music.mp3 \
  -filter_complex "[1:a]volume=1.0[vo]; [2:a]volume=0.1[bg]; [vo][bg]amix=inputs=2[aout]" \
  -map 0:v -map "[aout]" \
  -c:v copy out/final.mp4

# Trim audio to video length (avoid overrun)
ffmpeg -i out/video.mp4 -i music.mp3 \
  -map 0:v -map 1:a \
  -shortest -c:v copy out/trimmed_audio.mp4
```

---

## Format Conversions

```bash
# MP4 → Instagram Reel compatible (H.264, AAC, yuv420p)
ffmpeg -i out/video.mp4 \
  -c:v libx264 -preset slow -crf 18 \
  -pix_fmt yuv420p \
  -c:a aac -b:a 192k \
  -movflags +faststart \
  out/instagram_reel.mp4

# MP4 → WebM (for web)
ffmpeg -i out/video.mp4 -c:v libvpx-vp9 -b:v 2M -c:a libopus out/video.webm

# MP4 → GIF (preview)
ffmpeg -i out/video.mp4 -vf "fps=15,scale=480:-1:flags=lanczos,split[s0][s1];[s0]palettegen[p];[s1][p]paletteuse" out/preview.gif

# Extract thumbnail at 1s mark
ffmpeg -i out/video.mp4 -ss 00:00:01 -frames:v 1 out/thumbnail.jpg
```

---

## Color Grading

```bash
# Cinematic color grade (desaturate + teal shadow + orange highlight)
ffmpeg -i out/video.mp4 \
  -vf "curves=r='0/0 0.5/0.48 1/0.95':g='0/0 0.5/0.5 1/1':b='0/0 0.5/0.52 1/1',hue=s=0.85,vignette=angle=PI/4" \
  out/graded.mp4

# Film look (slight warm highlights)
ffmpeg -i out/video.mp4 \
  -vf "curves=r='0/0 0.5/0.55 1/1':g='0/0 0.5/0.5 1/0.95':b='0/0 0.5/0.45 1/0.85'" \
  out/warm_grade.mp4

# High contrast (editorial/Bloomberg)
ffmpeg -i out/video.mp4 \
  -vf "curves=all='0/0 0.3/0.2 0.7/0.85 1/1',eq=contrast=1.1:saturation=0.9" \
  out/editorial.mp4

# Pure B&W cinematic
ffmpeg -i out/video.mp4 \
  -vf "hue=s=0,curves=all='0/0 0.3/0.25 0.7/0.8 1/1',vignette" \
  out/bw.mp4
```

---

## Resize / Reformat

```bash
# Horizontal (16:9) → Vertical (9:16) with blur background
ffmpeg -i horizontal.mp4 \
  -vf "split[original][copy]; \
       [copy]scale=1080:1920,boxblur=20:5[blurred]; \
       [original]scale=1080:-1[scaled]; \
       [blurred][scaled]overlay=(W-w)/2:(H-h)/2" \
  vertical_1080x1920.mp4

# Crop to exact dimensions
ffmpeg -i video.mp4 -vf "crop=1080:1920:0:0" cropped.mp4

# Scale to 4K
ffmpeg -i video.mp4 -vf "scale=3840:2160:flags=lanczos" -c:v libx264 -crf 16 4k.mp4

# Scale down for preview
ffmpeg -i video.mp4 -vf scale=540:960 -c:v libx264 -crf 28 preview_540p.mp4
```

---

## Speed / Timing

```bash
# Slow motion (0.5x speed)
ffmpeg -i video.mp4 -vf "setpts=2.0*PTS" -af "atempo=0.5" slow.mp4

# Speed up (2x)
ffmpeg -i video.mp4 -vf "setpts=0.5*PTS" -af "atempo=2.0" fast.mp4

# Freeze last frame for 3 seconds
ffmpeg -i video.mp4 -vf "tpad=stop_mode=clone:stop_duration=3" with_freeze.mp4
```

---

## Batch / Pipeline

```bash
#!/bin/bash
# Full production pipeline: render → grade → audio merge → Instagram export

echo " Step 1: Render Remotion..."
npx remotion render src/index.ts MyScene temp/raw.mp4 --jpeg-quality=95

echo " Step 2: Color grade..."
ffmpeg -i temp/raw.mp4 \
  -vf "curves=r='0/0 0.5/0.48 1/0.95':g='0/0 0.5/0.5 1/1':b='0/0 0.5/0.52 1/1',vignette" \
  temp/graded.mp4 -y

echo " Step 3: Add music..."
ffmpeg -i temp/graded.mp4 -i assets/music.mp3 \
  -map 0:v -map 1:a -shortest \
  -c:v copy -c:a aac -b:a 192k \
  temp/with_audio.mp4 -y

echo " Step 4: Instagram encode..."
ffmpeg -i temp/with_audio.mp4 \
  -c:v libx264 -preset slow -crf 18 \
  -pix_fmt yuv420p -movflags +faststart \
  out/final_instagram.mp4 -y

echo "yes Done! → out/final_instagram.mp4"
```

---

## Instagram/TikTok Specs Cheatsheet

```
Format:   MP4 (H.264 + AAC)
Reel:     1080 × 1920 (9:16), 30fps, max 90s
Feed:     1080 × 1080 (1:1) or 1080 × 1350 (4:5)
Story:    1080 × 1920 (9:16), max 15s
YouTube:  1920 × 1080 or 3840 × 2160
YT Short: 1080 × 1920 (9:16), max 60s
CRF:      18-23 (lower = better quality, larger file)
Bitrate:  3.5-8 Mbps for 1080p
Audio:    AAC 192kbps stereo
```
