# Dart: testing
Load with rules/dart.md when the task touches testing.

## Do
- Put tests in `test/` mirroring `lib/`, with files ending in `_test.dart`.
- Use `package:test` for pure Dart and `flutter_test` for widgets; group related cases with `group()`.
- Write widget tests with `testWidgets`, pump with `await tester.pumpWidget(...)`, and find with `find.byKey`, `find.text` or `find.byType`.
- Use `await tester.pumpAndSettle()` after animations, and `tester.pump(duration)` when you need to step time.
- Add `Key('submit-button')` to widgets that tests must find, instead of relying on widget tree position.
- Mock dependencies with `mocktail` (no code generation) or `mockito` with `@GenerateMocks`.
- Inject dependencies through constructors or providers so tests can swap in fakes.
- Use `fake_async` or `clock` to control time instead of waiting for real timers.
- Write golden tests with `matchesGoldenFile('goldens/card.png')` for key components, run on one fixed platform in CI.
- Write end-to-end flows with the `integration_test` package and run them on a device or emulator.
- Test state management directly: unit test blocs with `bloc_test` or Riverpod providers with a `ProviderContainer`.
- Collect coverage with `flutter test --coverage` and keep changed files at or above 80 percent.

## Avoid
- `Future.delayed` in tests to wait for work. Use `pumpAndSettle`, `fake_async` or await the future.
- Finding widgets by index such as `find.byType(Text).at(3)`. Use keys or semantic labels.
- Real HTTP calls in unit tests. Use a mock client such as `MockClient` from `package:http/testing.dart`.
- Golden files generated on a developer laptop and compared in Linux CI. Generate and compare on the same platform.
- One giant test that walks the whole app. Split into focused widget tests plus a few integration flows.

## Check
- `flutter test` (or `dart test` for pure Dart) passes.
- `flutter test --coverage` then `genhtml coverage/lcov.info -o coverage/html` shows the changed files covered.
- `flutter test integration_test` passes on an emulator before release.
