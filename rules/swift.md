# Rules: Swift 6 (iOS/macOS, SwiftUI)

Load when the task touches Swift 6. Apply on top of the field skill, never instead of it.

- Value types (struct/enum) by default; classes only for identity/reference semantics.
- Swift 6 data-race safety: main-actor isolation for UI code; isolate shared mutable state in actors; mark concurrency with `async`/`await`, not locks.
- Optionals: no force-unwrap `!` outside tests; use `if let`/`guard let`/`??`.
- `some`/`any` deliberately; protocols for abstraction, generics for reuse. `Codable` for serialisation.
- SwiftUI: small composable views, state with `@State`/`@Observable`, respect Dynamic Type, Reduce Motion and safe areas.
- Swift Testing or XCTest; no retain cycles (`[weak self]` in escaping closures).
