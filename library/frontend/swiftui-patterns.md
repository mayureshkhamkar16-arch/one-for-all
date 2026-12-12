---
name: swiftui-patterns
description: Builds SwiftUI apps with Observation-based state, value-driven navigation, small composable views and previews that keep UI fast and testable.
category: frontend
triggers: [swiftui, observable, swiftui state, navigationstack, swiftui performance, swiftui architecture, swiftui previews]
agents: [mobile-master, language-reviewer, deep-modules]
---
# SwiftUI Patterns

You get SwiftUI screens with clear state ownership, `@Observable` models, data-driven navigation, and views small enough to preview and test.

## When to use
- Building new screens in SwiftUI for iOS, iPadOS, macOS or visionOS.
- Views re-render too often or state updates do not show.
- Navigation is tangled with many booleans for pushes and sheets.
- Migrating from `ObservableObject` and `@Published` to Observation.

## Steps
1. Choose state wrappers by ownership:
   - `@State` for view-local values and for owning an `@Observable` model instance.
   - `@Binding` to let a child edit parent-owned values.
   - `@Bindable` to create bindings into an `@Observable` model passed in.
   - `@Environment` for app-wide dependencies and models injected high in the tree.
2. Model with the Observation framework (iOS 17 and later):
   ```swift
   @Observable final class CartModel {
     var items: [Item] = []
     var total: Decimal { items.reduce(0) { $0 + $1.price } }
   }
   ```
   Views re-render only when properties they read change.
3. Keep views small: extract subviews as separate structs when a `body` grows past roughly 40 lines or a part depends on different state.
4. Drive navigation from data with `NavigationStack(path:)` and `navigationDestination(for:)`; store the path in a model so deep links and state restoration can set it.
5. Present sheets and alerts from optional item state (`.sheet(item:)`) instead of many booleans.
6. Load async data with `.task` (cancelled automatically when the view disappears) or `.task(id:)` to reload when an input changes.
7. Use stable identity in lists: `Identifiable` models with persistent ids, never indices for mutable collections.
8. Keep side effects and networking in models or services, not in `body`.
9. Write `#Preview` blocks for each state (loading, empty, error, full) using fake data.
10. Support accessibility: Dynamic Type, `accessibilityLabel` for icon-only buttons, and grouping with `accessibilityElement(children:)`.
11. Profile with the SwiftUI instrument in Instruments to find views that update too often.

## Checks (done when)
- Each piece of state has one owner and flows down by value, binding or environment.
- No `ObservableObject` remains in new code targeting iOS 17 and later.
- Navigation can be driven programmatically from a path value.
- Previews exist for loading, empty, error and populated states.
- Screens work at the largest accessibility text size without clipping.

## Pitfalls
- Creating an `@Observable` model inside `body` or as a plain `let` recreates it on every render; own it with `@State`.
- Heavy computation in `body` runs often; compute in the model.
- Using `.onAppear` with an unstructured `Task` leaks work after the view goes away; prefer `.task`.
- `AnyView` erases type information and hurts diffing; use `@ViewBuilder` or `Group`.
- Unstable ids in `ForEach` cause wrong animations and lost state.
