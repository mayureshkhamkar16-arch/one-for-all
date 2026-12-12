---
name: flutter-code-review
description: Reviews Flutter and Dart pull requests for correctness, rebuild performance, async safety, platform behavior and test coverage with clear findings.
category: frontend
triggers: [flutter code review, review dart, flutter pr, dart lint, flutter best practices, widget review, review flutter app]
agents: [code-review-jury, language-reviewer, mobile-master]
---
# Flutter Code Review

You return a review that flags real bugs and risks first, then performance and maintainability issues, each with a location and a concrete fix.

## When to use
- Reviewing a Flutter pull request before merge.
- Auditing an inherited Flutter codebase.
- Setting review standards for a Flutter team.
- A release candidate needs a focused risk review.

## Steps
1. Run tooling first and paste results into the review context: `flutter analyze`, `dart format --set-exit-if-changed .`, `flutter test --coverage`. Do not hand-review what tools catch.
2. Correctness and async safety:
   - `BuildContext` used after `await` without `context.mounted` check.
   - `StreamSubscription`, `AnimationController`, `TextEditingController`, `FocusNode` and timers disposed in `dispose`.
   - Futures not awaited or errors swallowed; missing `try` and `catch` on network and platform calls.
   - `setState` called after dispose.
3. State and architecture:
   - Business logic or HTTP calls inside widgets.
   - State management approach consistent with the rest of the app.
   - Models immutable with value equality; no mutable shared singletons.
4. Rebuild performance:
   - Missing `const` constructors on static subtrees.
   - Large `build` methods watching broad state; prefer selectors.
   - `ListView(children: [...])` for long or unbounded lists instead of builders.
   - Expensive work (parsing, sorting) inside `build`.
5. Platform and UI:
   - Text scales with system font size and layouts do not overflow at large sizes.
   - `SafeArea` and keyboard insets handled.
   - Semantics labels on icon buttons and custom controls.
   - Platform-specific behavior (back gesture, permissions) checked on both iOS and Android.
6. Security: no secrets or API keys in Dart source or assets; tokens stored with secure storage; input validated before use.
7. Tests: new logic has unit tests, new screens have widget tests, and golden tests are updated intentionally.
8. Write findings grouped by severity (blocker, should fix, nit), each with file and line, why it matters, and a suggested change. Keep nits few.

## Checks (done when)
- Analyzer, formatter and tests pass, or failures are listed as blockers.
- Every finding has a location, reason and fix.
- All controllers and subscriptions introduced in the PR are confirmed disposed.
- Async context usage is checked in every changed widget.
- The review states a clear verdict: approve, approve with changes, or request changes.

## Pitfalls
- Spending the review on style that the formatter and linter already handle.
- Approving widget changes without running the app at large text sizes and on both platforms.
- Missing leaks because `dispose` is not checked for new controllers.
- Asking for large refactors in a bug-fix PR; file a follow-up instead.
- Accepting updated golden files without looking at the visual diff.
