---
name: swift-concurrency
description: Adopts Swift structured concurrency and Swift 6 data-race safety with actors, Sendable types and main-actor UI code, fixing warnings properly.
category: frontend
triggers: [swift concurrency, async await swift, swift 6 migration, sendable, mainactor, actor isolation, data race swift, task group]
agents: [language-reviewer, mobile-master, debug-loop]
---
# Swift Concurrency and Data-Race Safety

You move code to async and await with clear isolation: UI on the main actor, shared mutable state in actors, and Sendable values crossing boundaries, with the compiler proving no data races.

## When to use
- Migrating a module to the Swift 6 language mode or complete concurrency checking.
- Replacing completion handlers, Combine chains or GCD queues with async code.
- Crashes or UI glitches from updates off the main thread.
- Compiler errors about Sendable, isolation or capturing non-Sendable values.

## Steps
1. Turn on checking incrementally: set Strict Concurrency Checking to Complete per target in Xcode (or adopt the Swift 6 language mode per package target via `swiftLanguageModes`), and fix one module at a time, leaf modules first.
2. Isolate UI code to the main actor: mark view models and UI-facing types `@MainActor`. On newer toolchains you can make main actor the default isolation for app targets; confirm the setting for your Swift version.
3. Make values that cross isolation boundaries `Sendable`: prefer structs and enums with Sendable members; make classes `final` with immutable `let` properties, or convert them to actors.
4. Protect shared mutable state with an actor instead of locks or serial queues:
   ```swift
   actor ImageCache {
     private var store: [URL: Data] = [:]
     func data(for url: URL) -> Data? { store[url] }
     func insert(_ data: Data, for url: URL) { store[url] = data }
   }
   ```
5. Use structured concurrency: `async let` for a fixed number of parallel calls, `withThrowingTaskGroup` for dynamic fan-out, so cancellation and errors propagate.
6. Avoid unstructured `Task { }` except at entry points (UI events, app lifecycle); store the task and cancel it when its owner goes away. Use `Task.detached` rarely and deliberately.
7. Bridge callback APIs with `withCheckedThrowingContinuation`, resuming exactly once on every path; bridge delegate streams with `AsyncStream`.
8. Respect cancellation in long loops with `try Task.checkCancellation()`.
9. Watch for actor reentrancy: state can change across any `await` inside an actor method; re-check invariants after suspension points.
10. Use `nonisolated` for pure members that do not touch isolated state, and `@preconcurrency import` only as a temporary bridge for modules not yet annotated.
11. Run tests and the app with Thread Sanitizer enabled to catch remaining races in code outside the compiler's view.

## Checks (done when)
- Target builds with complete checking or Swift 6 mode and zero concurrency warnings.
- No `@unchecked Sendable` or `nonisolated(unsafe)` without a comment proving safety.
- All UI updates happen on the main actor.
- Every continuation resumes exactly once, verified by tests for success, failure and cancellation.
- Thread Sanitizer reports no races in the test suite.

## Pitfalls
- Silencing errors with `@unchecked Sendable` moves the race to runtime; fix the type instead.
- Assuming actor methods run atomically across `await`; reentrancy can interleave calls.
- Wrapping everything in `Task { @MainActor in }` hides design problems and loses structured cancellation.
- Blocking an actor with synchronous heavy work stalls all callers; move CPU work off the actor.
- Mixing semaphores with async code can deadlock the cooperative thread pool; never wait synchronously on async work.
