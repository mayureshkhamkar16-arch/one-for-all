# Swift: patterns
Load with rules/swift.md when the task touches patterns.

## Do
- Default to `struct` and `enum`; mark classes `final` unless designed for inheritance.
- Model screen and network states as enums with associated values.
- Use `@Observable` (Observation) for view models on iOS 17 plus.
- Isolate shared mutable state in an `actor`; make crossing types `Sendable`.
- Use structured concurrency: `async let` and `withThrowingTaskGroup`; call `try Task.checkCancellation()` in long loops.
- Use typed throws `throws(ParseError)` where callers handle a closed set of errors.
- Inject dependencies through initialisers or SwiftUI `Environment`.
- Put protocol conformances in extensions, one per protocol.
- Exit early with `guard`.
- Use `Codable` with `CodingKeys` and custom decoding for edge cases.
- Apply the narrowest access level: `private`, `fileprivate`, `internal`, `package`.

## Avoid
- Massive view controllers or views. Split by responsibility.
- Force unwraps outside tests.
- `Task.detached` without a reason. Use `Task` to inherit context.
- `@unchecked Sendable` without a comment explaining the invariant.
- `NotificationCenter` as a general event bus.

## Check
- `swiftlint --strict`
- `swift build -Xswiftc -strict-concurrency=complete` on Swift 5.10, or the Swift 6 language mode.
- `swift-format lint --recursive Sources`
