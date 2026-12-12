# React Native: testing
Load with rules/react-native.md when the task touches testing.

## Do
- Run Jest with the `jest-expo` preset or `@react-native/jest-preset` (RN 0.85+; `preset: 'react-native'` is gone in 0.87).
- Render with `@testing-library/react-native` and query by role, label and text (`screen.getByRole('button', { name: 'Save' })`).
- Drive interactions with `userEvent.setup()` and `await user.press(button)`; use `fireEvent` only for events user-event lacks.
- Mock native modules at the boundary: `react-native-reanimated/mock`, the AsyncStorage jest mock, and `jest.mock` for custom modules.
- Wrap screens in `NavigationContainer` and the providers they need in a shared render helper.
- Mock the network with MSW (`msw/native`).
- Use Jest fake timers for debounce and animation timing.
- Assert accessibility props: `accessibilityLabel`, `accessibilityRole`, `accessibilityState`.
- Cover journeys with Maestro flows or Detox on both iOS and Android.
- Run e2e against a release-like build, not only the debug bundle.

## Avoid
- Testing native code through Jest. Mock it and cover it in e2e.
- `testID` as the default query. Use accessible queries first.
- Sleeps in e2e flows. Wait for elements.
- Testing only one platform.

## Check
- `npx jest --coverage`
- `maestro test .maestro/`
- `detox test --configuration ios.sim.release`
