---
name: swift-protocol-di-testing
description: Makes Swift code testable with protocol-based dependency injection and the Swift Testing framework, using fakes instead of network or disk.
category: frontend
triggers: [swift testing, dependency injection swift, protocol mock, xctest, unit test ios, testable swift, swift fakes]
agents: [tdd-loop, language-reviewer, mobile-master]
---
# Swift Dependency Injection and Testing

You get Swift types that receive their dependencies through initializers behind small protocols, and fast tests written with Swift Testing that use fakes.

## When to use
- View models or services call `URLSession.shared`, `Date()` or `UserDefaults.standard` directly.
- Tests are slow, flaky or need a network.
- Adopting Swift Testing alongside or instead of XCTest.
- Designing a new feature that must be unit tested.

## Steps
1. Find hidden dependencies: network, clock, storage, random, location, analytics. Each becomes a small protocol describing what the feature needs, not the whole SDK.
   ```swift
   protocol OrdersAPI: Sendable { func fetchOrders() async throws -> [Order] }
   protocol DateProvider: Sendable { func now() -> Date }
   ```
2. Inject through the initializer with production defaults set at the composition root (app entry), not inside the type:
   ```swift
   @MainActor @Observable final class OrdersModel {
     private let api: OrdersAPI
     init(api: OrdersAPI) { self.api = api }
   }
   ```
3. Write real implementations (`LiveOrdersAPI`) and simple fakes for tests that return canned data or record calls. Prefer fakes over mocking frameworks.
4. Write tests with Swift Testing: `import Testing`, `@Test` functions, `#expect` for checks and `#require` to unwrap or stop early.
   ```swift
   @Test func loadsOrders() async throws {
     let model = await OrdersModel(api: FakeOrdersAPI(result: .success([.sample])))
     await model.load()
     #expect(await model.orders.count == 1)
   }
   ```
5. Use parameterized tests with `@Test(arguments:)` for input tables, and group with `@Suite`.
6. Test failure paths: make fakes throw, and assert the model exposes an error state.
7. Control time with an injected clock; avoid real sleeps in tests.
8. Keep XCTest for UI tests and performance tests; both frameworks can live in the same test target.
9. For SwiftUI, test the model rather than view layout; use previews with fakes for visual states.
10. Run tests in CI with `xcodebuild test` or `swift test`, with parallel execution enabled.

## Checks (done when)
- No production type reaches a global singleton for network, storage or time.
- Unit tests run without network access and finish in seconds.
- Each model has tests for success, empty and failure paths.
- Fakes are small and live in the test target.
- CI runs the suite on every pull request.

## Pitfalls
- Huge protocols mirroring an entire SDK make fakes painful; define only what the feature uses.
- Service locators hidden behind globals are still hidden dependencies; inject explicitly.
- Over-mocking every call couples tests to implementation; assert outcomes, not call order.
- Forgetting `Sendable` on protocols used across actors triggers Swift 6 errors later.
- Shared mutable fakes between parallel tests cause flakes; create fresh fakes per test.
