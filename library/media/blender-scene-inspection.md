---
name: blender-scene-inspection
description: Inspects a .blend file headless with Python to report objects, cameras, materials, missing files, animation ranges and polycounts before rendering or handoff.
category: media
triggers: [inspect blend file, blender scene report, missing textures, blender audit, blender python inspect, check blend file]
agents: [motion-master, understand-anything]
---
# Blender scene inspection

A headless report of what a .blend contains and what will break, produced before anyone spends render time.

## When to use
- Receiving a .blend from a client, marketplace or another artist.
- Before a farm or CI render, to catch missing assets and wrong settings.
- Auditing third-party assets for licence notes and polycount budgets.
- Debugging why a render differs from the artist's machine.

## Steps
1. Run without the UI and without user add-ons: `blender -b asset.blend --factory-startup --python inspect.py > report.txt`.
2. Core report script:
   ```python
   import bpy, os
   s = bpy.context.scene
   print("blender", bpy.app.version_string, "engine", s.render.engine)
   print("res", s.render.resolution_x, s.render.resolution_y, s.render.resolution_percentage, "fps", s.render.fps)
   print("frames", s.frame_start, s.frame_end, "camera", s.camera.name if s.camera else None)
   for o in bpy.data.objects:
       tris = sum(len(p.vertices) - 2 for p in o.data.polygons) if o.type == 'MESH' else 0
       print(o.type, o.name, "tris", tris, "mods", [m.type for m in o.modifiers], "hidden_render", o.hide_render)
   for img in bpy.data.images:
       path = bpy.path.abspath(img.filepath) if img.filepath else ""
       print("image", img.name, "packed", bool(img.packed_file), "missing", bool(path) and not img.packed_file and not os.path.exists(path))
   for lib in bpy.data.libraries: print("library", lib.filepath)
   for c in bpy.data.cameras: print("cam", c.name, "lens", c.lens, "sensor", c.sensor_width)
   ```
3. List every external path with `bpy.utils.blend_paths(absolute=True)` and flag those that do not exist; also check linked libraries.
4. Animation: for objects with `animation_data` and an `action`, print `action.frame_range` and compare with the scene range. Blender 4.4 introduced slotted and layered actions and the legacy `action.fcurves` access was removed in 5.0; read fcurves through the version-appropriate path.
5. Materials: list materials per object and node types used; flag image nodes with no image and procedural nodes that are heavy for EEVEE.
6. Units and scale: print `s.unit_settings.system` and `scale_length`, and object `dimensions` for products where real size matters.
7. Settings drift: print color management (`s.view_settings.view_transform`, `look`), samples, denoiser, and output format; compare to the project spec.
8. Licence notes: read any text blocks (`bpy.data.texts`) and custom properties for author and licence; record source and licence in the ledger.
9. Optional fixes: `bpy.ops.file.make_paths_relative()`, `bpy.ops.file.pack_all()`, purge unused data with `bpy.data.orphans_purge()`, then save a copy with `bpy.ops.wm.save_as_mainfile(filepath="clean.blend")`.

## Checks (done when)
- Report shows zero missing images, libraries or caches.
- Scene frame range, resolution, fps and camera match the render spec.
- Total triangle count is within the budget for the target (real-time or offline).
- Every third-party asset in the file has a source and licence recorded.
- A test render of one frame matches the artist's reference frame.

## Pitfalls
- Opening without `--factory-startup` lets local add-ons hide problems.
- Relative paths (`//textures/`) break when the .blend is moved without its folder.
- Counting only vertices; modifiers like subdivision multiply render cost, so evaluate with the depsgraph when needed.
- Scripts that use legacy `action.fcurves` access fail on Blender 5.0 and later; branch on `bpy.app.version`.
