# Swift: testing
Load with rules/swift.md when the task touches testing.

## Do
- Write new tests with Swift Testing: `@Test`, `#expect`, `try #require`.
- Parameterise with `@Test(arguments: [...])`.
- Test async code as `@Test func load() async throws` and use `confirmation` for callbacks.
- Keep XCTest for UI tests (`XCUIApplication`) and `measure(metrics:)` performance tests.
- Inject dependencies through protocols or closures; pass fakes in tests.
- Inject time as `any Clock<Duration>` so tests control it.
- Stub networking with a custom `URLProtocol` subclass registered on the test session.
- Mark UI state tests `@MainActor`.
- Turn on Thread Sanitizer in a test plan configuration.
- Set `accessibilityIdentifier` on controls the UI tests drive.
- Snapshot views with swift-snapshot-testing where layout matters.

## Avoid
- `sleep` or long `XCTWaiter` timeouts. Await or use expectations.
- Singletons that leak state between tests.
- Tests that call production APIs.
- UI tests for logic a unit test can cover.
- Asserting on private state. Assert observable outputs.

## Check
- `swift test --parallel`
- `xcodebuild test -scheme App -destination 'platform=iOS Simulator,name=<simulator name>' -enableCodeCoverage YES`
- `xcrun xccov view --report --only-targets <path>.xcresult`
