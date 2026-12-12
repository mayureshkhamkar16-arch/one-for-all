# React Native: performance
Load with rules/react-native.md when the task touches performance.

## Do
- Keep Hermes and the New Architecture enabled.
- Tune `FlatList`: `keyExtractor`, `getItemLayout` for fixed rows, `initialNumToRender`, `windowSize`, `removeClippedSubviews`.
- Use FlashList for very large or complex lists.
- Memoise list rows with `React.memo` and pass a stable `renderItem` via `useCallback`.
- Run animations and gestures on the UI thread with Reanimated worklets and Gesture Handler.
- Set `useNativeDriver: true` for the core `Animated` API.
- Display images with `expo-image` with caching, sized to the view.
- Defer heavy work after navigation transitions with `requestIdleCallback` (`InteractionManager` was removed in RN 0.87).
- Enable `inlineRequires` in the Metro transformer to cut startup time.
- Profile on a real mid-range Android device in a release build.
- Track bundle size and remove unused dependencies.

## Avoid
- JS-driven animations on the JS thread.
- Full-resolution images in small views.
- Anonymous `renderItem` functions with heavy rows.
- `console.log` in release builds.

## Check
- Perf Monitor from the Dev Menu on a release-like build: JS and UI threads near 60 FPS.
- `adb shell dumpsys gfxinfo <package>` for janky frame counts.
- `npx react-native-bundle-visualizer`
