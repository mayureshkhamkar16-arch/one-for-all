# Swift: performance
Load with rules/swift.md when the task touches performance.

## Do
- Profile with Instruments: Time Profiler, Allocations, Leaks and the SwiftUI template.
- Mark intervals with `OSSignposter` to measure specific work.
- Keep SwiftUI `body` cheap; move work into models and cache derived values.
- Use `LazyVStack`, `LazyVGrid` and `List` for long collections.
- Keep views small so Observation tracks fewer dependencies per view.
- Call `reserveCapacity` before filling large arrays.
- Mark classes `final` and members `private` to allow static dispatch.
- Downsample large images with `CGImageSourceCreateThumbnailAtIndex` before display.
- Run IO and heavy work off the main actor.
- Cache with `NSCache`, which evicts under memory pressure.
- Measure launch with `XCTApplicationLaunchMetric` and collect field data with MetricKit.

## Avoid
- `AnyView` in hot views. Use `@ViewBuilder` and generics.
- Creating `DateFormatter` or `NumberFormatter` per cell. Reuse one or use `.formatted()`.
- File or network IO on the main thread.
- Retain cycles from escaping closures. Capture `[weak self]`.
- Large value types copied in tight loops without need.

## Check
- `xcrun xctrace record --template 'Time Profiler' --launch -- <path-to-app>`
- XCTest `measure(metrics: [XCTClockMetric(), XCTMemoryMetric()])` in CI.
- Xcode Memory Graph Debugger shows no leaked view models after dismissing screens.
