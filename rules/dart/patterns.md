# Dart: patterns
Load with rules/dart.md when the task touches patterns.

## Do
- Keep sound null safety on and model optional values with `T?`; use `late` only when initialization is guaranteed before use.
- Use `final` for locals and fields by default and `const` constructors for widgets and values that never change.
- Use Dart 3 records and patterns: `final (lat, lng) = point;` and `switch` expressions with exhaustive matching.
- Model closed state with `sealed class` hierarchies so `switch` forces every case to be handled.
- Generate immutable data classes with `freezed` or write `copyWith`, `==` and `hashCode` with care.
- Separate layers: UI widgets, state (bloc, Riverpod or `ChangeNotifier`), repositories, and data sources.
- Keep widgets small; extract a widget class instead of a helper method that returns a widget, so it can rebuild alone.
- Return typed results for expected failures (a sealed `Result` type) and throw only for programmer errors.
- Use `async`/`await` with `try`/`catch` around IO, and always handle errors on `Stream` subscriptions with `onError`.
- Cancel subscriptions and dispose controllers (`TextEditingController`, `AnimationController`, `StreamSubscription`) in `dispose()`.
- Check `if (!context.mounted) return;` after an `await` before using `BuildContext`.
- Follow `package:lints/recommended.yaml` or `flutter_lints` and add stricter rules in `analysis_options.yaml`.

## Avoid
- Calling `setState` after `dispose`. Check `mounted` first or cancel the work in `dispose`.
- Business logic inside `build()`. Move it to the state layer and keep `build` pure.
- Using `dynamic` to silence type errors. Model the type or use `Object?` with a check.
- The `!` operator on values that can really be null. Handle the null case explicitly.
- Global mutable singletons for state. Use a provider or dependency injection so tests can replace them.

## Check
- `dart analyze --fatal-infos` reports no issues.
- `dart format --output=none --set-exit-if-changed .` exits 0.
- `dart fix --dry-run` lists no pending fixes.
