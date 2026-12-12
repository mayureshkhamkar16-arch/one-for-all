---
name: react-native-patterns
description: Builds React Native and Expo apps with sound navigation, list performance, native module boundaries and platform-aware UI that feels native.
category: frontend
triggers: [react native, expo, flatlist slow, react navigation, expo router, native module, rn performance, mobile app react]
agents: [mobile-master, speed-engineer, language-reviewer]
---
# React Native and Expo Patterns

You get a React Native app with typed navigation, smooth long lists, animations off the JS thread, and platform differences handled on purpose.

## When to use
- Starting a mobile app with React Native or Expo.
- Scrolling is janky or screens mount slowly.
- Deciding between Expo managed workflow, prebuild, or bare native projects.
- Adding a native SDK or custom native module.

## Steps
1. Start with Expo (`npx create-expo-app@latest`) unless you need native code Expo cannot host; with prebuild and config plugins most native SDKs still work.
2. Navigation: use Expo Router (file-based) or React Navigation with typed route params. Keep deep link config and auth gating in one place.
3. Lists: use `FlatList` or `FlashList` for anything longer than a screen; provide `keyExtractor`, memoized `renderItem`, and stable item heights where possible (`getItemLayout` for FlatList).
4. Keep the JS thread free:
   - Run animations and gestures with Reanimated worklets and Gesture Handler.
   - Defer heavy work until after transitions finish.
   - Avoid inline object styles on hot list rows; use `StyleSheet.create`.
5. Use the New Architecture (Fabric, TurboModules) on current versions and check each library's compatibility before upgrading.
6. Fetch with a query cache (TanStack Query) and handle offline: detect connectivity with `@react-native-community/netinfo`, cache responses, and queue mutations if needed.
7. Store secrets and tokens in secure storage (`expo-secure-store` or Keychain/Keystore wrappers), never `AsyncStorage`.
8. Handle platform differences explicitly with `Platform.select` or `.ios.tsx`/`.android.tsx` files: safe areas (`react-native-safe-area-context`), Android back button, keyboard avoidance, status bar style.
9. Support accessibility: `accessibilityRole`, `accessibilityLabel`, dynamic font sizes (do not disable `allowFontScaling` globally), and 44 by 44 pt touch targets.
10. Profile with the React Native DevTools and the performance monitor; test on a low-end Android device, not only simulators.
11. Test logic with Jest and React Native Testing Library, and flows with an e2e tool such as Maestro or Detox.

## Checks (done when)
- Long lists scroll at a steady frame rate on a low-end Android device.
- Tokens live in secure storage; nothing sensitive is in AsyncStorage or logs.
- Every screen respects safe areas and works with the largest system font size.
- Deep links open the correct screen with typed params, including when logged out.
- E2E covers sign in and one core flow on both platforms.

## Pitfalls
- Using `ScrollView` with `map` for long lists renders everything at once and stalls.
- Animating with JS-driven state updates drops frames under load; use the native or UI thread.
- Testing only on iOS simulators hides Android performance and back button issues.
- Upgrading React Native without checking third-party native libraries breaks builds; read upgrade notes and use the upgrade helper diff.
- Hard-coding status bar and notch padding instead of safe area insets.
