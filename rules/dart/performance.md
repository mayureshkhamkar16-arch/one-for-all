# Dart: performance
Load with rules/dart.md when the task touches performance.

## Do
- Profile in profile mode only: `flutter run --profile`, then use DevTools Performance and CPU Profiler; debug mode timings are not real.
- Keep frames under 16 ms (60 Hz) or 8 ms (120 Hz); check the UI and raster threads separately.
- Mark widgets `const` wherever possible so Flutter skips rebuilding them.
- Use `ListView.builder`, `GridView.builder` or slivers for long lists so only visible items build.
- Set `itemExtent` or `prototypeItem` on lists with fixed-height rows to skip layout work.
- Narrow rebuilds: `select` in Riverpod or `BlocSelector`, and `ValueListenableBuilder` for single values.
- Wrap independently animating parts in `RepaintBoundary` when DevTools shows large repaints.
- Move heavy CPU work off the UI isolate with `Isolate.run(() => parse(data))` (Dart 2.19 or later) or `compute`.
- Size images to their display: `cacheWidth` and `cacheHeight` on `Image`, and cache network images with `cached_network_image`.
- Precache critical images with `precacheImage` before the screen that needs them.
- Build release with `--split-debug-info` and check app size with `flutter build apk --analyze-size`.
- Use `const` collections and avoid creating new lists or closures in `build` for every frame.

## Avoid
- `Opacity` widgets in animations. Use `FadeTransition` or `AnimatedOpacity`, which avoid offscreen layers.
- `ClipRRect` and `saveLayer` heavy effects on many list items. Use `borderRadius` on `DecoratedBox` instead.
- `shrinkWrap: true` on long lists inside scroll views. It lays out every child; use slivers.
- Parsing large JSON on the UI isolate. Run it with `Isolate.run`.
- Rebuilding the whole screen from a top-level `setState` for a small change. Push state down.

## Check
- `flutter run --profile` with DevTools shows no janky frames (red bars) on the changed screen.
- `flutter build apk --analyze-size` (or `appbundle`) shows no unexpected size growth.
- The DevTools "Track widget builds" option shows only the changed widgets rebuilding.
