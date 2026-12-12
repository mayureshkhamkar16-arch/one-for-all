---
name: flutter-dart-patterns
description: Structures Flutter apps in Dart with clear state management, layered architecture, efficient widgets and routing that scale across platforms.
category: frontend
triggers: [flutter, dart, flutter state management, riverpod, bloc, flutter architecture, go router, flutter performance]
agents: [mobile-master, language-reviewer, deep-modules]
---
# Flutter and Dart Patterns

You get a Flutter app with layered features, one state management approach, immutable models, efficient rebuilds and declarative routing.

## When to use
- Starting a Flutter app for mobile, web or desktop.
- Widgets mix UI, network calls and business rules.
- Frame drops when scrolling or animating.
- Choosing between Riverpod, Bloc, Provider, or built-in tools.

## Steps
1. Enable strict analysis: include `package:flutter_lints/flutter.yaml` (or a stricter set) in `analysis_options.yaml`, and turn on `strict-casts`, `strict-inference` and `strict-raw-types` under `analyzer.language`.
2. Organize by feature with layers inside each:
   ```
   lib/features/orders/
     data/        repositories, API clients, DTOs
     domain/      models, use cases (pure Dart)
     presentation/ widgets, controllers or blocs
   ```
3. Pick one state management approach for the app: Riverpod (providers, `AsyncNotifier`) or Bloc/Cubit. Keep business logic out of widgets.
4. Model data as immutable classes with `copyWith` and value equality (hand-written, or generated with `freezed`); parse JSON with `json_serializable` rather than manual maps.
5. Use sealed classes and switch expressions for UI state (Dart 3):
   ```dart
   sealed class OrdersState {}
   class Loading extends OrdersState {}
   class Loaded extends OrdersState { Loaded(this.items); final List<Order> items; }
   class Failed extends OrdersState { Failed(this.message); final String message; }
   ```
6. Keep rebuilds small: `const` constructors wherever possible, split large `build` methods into smaller widgets (classes, not helper methods), and select only needed state (`ref.watch(provider.select(...))` or `BlocSelector`).
7. Use `ListView.builder` or slivers for long lists, and cache images with appropriate sizes (`cacheWidth`, `cacheHeight`).
8. Route with `go_router` for deep links and web URLs; guard routes with redirect logic based on auth state.
9. After any `await` in a widget, check `context.mounted` before using `BuildContext`.
10. Run heavy CPU work in isolates (`Isolate.run`) to keep the UI thread free.
11. Profile in profile mode (`flutter run --profile`) with DevTools performance view, and test with `flutter test` plus `integration_test`.

## Checks (done when)
- `flutter analyze` reports zero issues and `dart format --set-exit-if-changed .` passes in CI.
- No widget calls HTTP clients or databases directly.
- UI states are sealed types handled exhaustively.
- Scrolling key lists shows no jank frames in profile mode on a mid-range device.
- Unit tests cover domain and controllers; widget tests cover key screens.

## Pitfalls
- Using `BuildContext` after an async gap crashes or targets a disposed widget; check `mounted`.
- Helper methods that return widgets defeat `const` and rebuild optimizations; use widget classes.
- Mixing several state management libraries confuses data flow.
- Profiling in debug mode gives misleading numbers; use profile mode on a real device.
- Loading full-resolution images into small thumbnails wastes memory and causes jank.
