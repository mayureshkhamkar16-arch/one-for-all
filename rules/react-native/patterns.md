# React Native: patterns
Load with rules/react-native.md when the task touches patterns.

## Do
- Type navigation: `NativeStackScreenProps<RootStackParamList, 'Profile'>`, or typed routes in Expo Router.
- Keep screens thin; move logic into hooks and services.
- Fetch through TanStack Query with a persisted cache for offline use; read connectivity from `@react-native-community/netinfo`.
- Define styles with `StyleSheet.create` and theme tokens; follow `useColorScheme` for dark mode.
- Use `useWindowDimensions` for responsive layout.
- Wrap screens in `SafeAreaView` from `react-native-safe-area-context`.
- Split platform code with `.ios.tsx` and `.android.tsx` files or `Platform.select`.
- Handle keyboards with `KeyboardAvoidingView` or `react-native-keyboard-controller`.
- Write native code as Turbo Modules or with the Expo Modules API.
- Configure builds in `app.config.ts` with EAS profiles per environment.
- Add an error boundary and crash reporting at the app root.
- Externalise strings for i18n from the first screen.

## Avoid
- `ScrollView` with `map` for long or unbounded lists.
- `Dimensions.get` once at module load. Use `useWindowDimensions`.
- `fetch` calls scattered through components.
- Business logic inside screen components.

## Check
- `npx tsc --noEmit`
- `npx eslint .`
- `npx expo-doctor` on Expo projects.
