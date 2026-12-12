---
name: blender-headless-render
description: Renders Blender scenes headless from the command line with pinned settings, seeded noise, frame ranges and GPU options, then encodes the frames with ffmpeg.
category: media
triggers: [blender render, blender command line, headless blender, render farm, blender python, cycles render, eevee render]
agents: [motion-master, devops-master]
---
# Blender headless render

Repeatable Blender renders driven by the CLI and a Python settings script, suitable for CI, servers and render farms.

## When to use
- 3D product shots, logo animations or scenes that must render on a server.
- Batch renders of many variants (colors, text, cameras).
- A render must match exactly across machines and reruns.
- The GUI is unavailable or too slow for long sequences.

## Steps
1. Pin the Blender version (record `blender --version`) and run with `--factory-startup` so user preferences and add-ons do not change output.
2. Argument order matters; Blender processes args left to right. Render a range to PNG frames:
   `blender -b scene.blend --factory-startup -E CYCLES -o //render/frame_#### -F PNG -x 1 -s 1 -e 240 -a`
   Single frame: replace `-s/-e/-a` with `-f 120`. GPU for Cycles: append `-- --cycles-device OPTIX` (or `CUDA`, `HIP`, `METAL`).
3. Apply settings from a script instead of trusting the saved file: `blender -b scene.blend --python settings.py -a` with
   ```python
   import bpy
   s = bpy.context.scene
   s.render.resolution_x, s.render.resolution_y, s.render.resolution_percentage = 1920, 1080, 100
   s.render.fps = 30; s.frame_start, s.frame_end = 1, 240
   s.cycles.samples = 256; s.cycles.use_denoising = True; s.cycles.seed = 0
   s.cycles.use_animated_seed = False   # True varies noise per frame; keep fixed for reproducibility
   s.view_settings.view_transform = 'AgX'  # 'Filmic' on versions before 4.0
   s.render.image_settings.file_format = 'PNG'; s.render.image_settings.color_depth = '16'
   ```
   Pass custom args after `--` and read them from `sys.argv[sys.argv.index('--') + 1:]`.
4. Keep it deterministic: no `random` without a fixed seed in scripts, bake simulations and particles to cache before rendering, and avoid drivers that read the clock.
5. Use EXR or 16-bit PNG for compositing; PNG 8-bit is fine for direct delivery.
6. Encode: `ffmpeg -framerate 30 -start_number 1 -i render/frame_%04d.png -c:v libx264 -crf 16 -pix_fmt yuv420p -movflags +faststart out.mp4`.
7. Distribute long renders by frame ranges across machines (`-s 1 -e 80`, `-s 81 -e 160` and so on) with the same file and settings; turn off Overwrite and turn on Placeholders in the output settings to skip existing frames when resuming.
8. Log render time per frame from stdout to spot outliers.

## Checks (done when)
- Rerunning a frame produces the same image (hash or SSIM 1.0 for CPU; near 1.0 across GPU types).
- Frame count on disk equals `frame_end - frame_start + 1` with no zero-byte files.
- Output resolution, fps and color transform match the spec in ffprobe and visually.
- All textures, HDRIs and models used are licensed and logged (Poly Haven assets are CC0; others vary).
- The script, Blender version and command line are saved with the output.

## Pitfalls
- Putting `-a` before `-o` or `-s/-e`; later args are ignored for that render.
- Missing textures render pink silently; run a scene inspection first.
- Unbaked physics differs between runs; bake caches.
- GPU and CPU Cycles results differ slightly; do not mix devices within one shot.
- Engine identifiers for EEVEE changed between versions; print `bpy.context.scene.render.engine` rather than guessing.
