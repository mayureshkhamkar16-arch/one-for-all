# Rules: React Native (New Architecture, Expo)

Load when the task touches React Native. Extends `rules/react.md`. Apply on top of the field skill, never instead of it.

- React Native 0.76 plus with the New Architecture and Hermes. Prefer Expo (SDK in step with RN) unless native needs rule it out.
- TypeScript `strict`; lint with `@react-native/eslint-config` or the Expo ESLint config.
- Navigation with typed React Navigation or Expo Router; type every screen's params.
- Server state with TanStack Query, local state with hooks, shared client state with a small store such as Zustand.
- Lists with `FlatList`, `SectionList` or FlashList; never `ScrollView` plus `map` for long data.
- Layout with `StyleSheet.create`, `useWindowDimensions` and `react-native-safe-area-context`.
- Touch targets with `Pressable`, `accessibilityRole` and `accessibilityLabel`; at least 44 by 44 points.
- Secrets never in the JS bundle; tokens in `expo-secure-store` or the Keychain and Keystore.
- Animations with Reanimated on the UI thread.
- Test with Jest and React Native Testing Library; end to end with Maestro or Detox on both platforms.
