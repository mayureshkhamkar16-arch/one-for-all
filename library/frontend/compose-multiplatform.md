---
name: compose-multiplatform
description: Builds shared UI and logic with Kotlin Multiplatform and Compose Multiplatform for Android, iOS and desktop while keeping native integration clean.
category: frontend
triggers: [compose multiplatform, kotlin multiplatform, kmp, shared ui kotlin, expect actual, ios compose, kmp architecture]
agents: [mobile-master, language-reviewer, archify]
---
# Kotlin and Compose Multiplatform

You get a Kotlin Multiplatform project where domain, data and most UI live in shared code, platform APIs sit behind small interfaces, and each platform still feels native.

## When to use
- One team ships Android and iOS apps and duplicates logic.
- An Android Compose app wants to reach iOS or desktop.
- Deciding how much to share: logic only, or logic plus UI.
- Integrating platform SDKs into shared code.

## Steps
1. Generate the project with the official Kotlin Multiplatform wizard and choose targets (Android, iOS, desktop, web as needed).
2. Structure source sets: `commonMain` for shared code, `androidMain` and `iosMain` for platform code, `commonTest` for shared tests.
3. Share in layers by confidence: start with domain and data (networking, storage, business rules), then share UI screens once the team is comfortable.
4. Use multiplatform libraries: Ktor for HTTP, kotlinx.serialization for JSON, kotlinx.coroutines and Flow for async, SQLDelight or Room (multiplatform) for storage, and a DI approach such as Koin or manual constructor injection.
5. Access platform APIs through interfaces in `commonMain` with platform implementations; use `expect`/`actual` for small primitives only.
   ```kotlin
   interface SecureStore { fun put(key: String, value: String); fun get(key: String): String? }
   // androidMain: EncryptedSharedPreferences or Keystore based; iosMain: Keychain based
   ```
6. Build shared screens with Compose Multiplatform, keep state in shared view models exposing `StateFlow`, and collect with lifecycle awareness.
7. Put strings, images and fonts in Compose resources so they are available on all targets, and plan localization there.
8. Embed shared UI in iOS with a `ComposeUIViewController` inside SwiftUI or UIKit, or keep native SwiftUI screens and share only logic where platform feel matters most.
9. Respect platform conventions: back gestures, safe areas, text input behavior, and accessibility semantics on each platform.
10. Expose a clean Swift-facing API from shared code: avoid leaking complex generics and sealed hierarchies without checking how they appear in Swift.
11. Run tests per target in CI (`./gradlew allTests` or target-specific test tasks) and build the iOS framework on macOS runners.

## Checks (done when)
- Domain and data layers compile in `commonMain` with no platform imports.
- Platform features are behind interfaces with implementations per target.
- Shared tests pass on JVM and iOS targets in CI.
- iOS screens pass accessibility checks with VoiceOver and Dynamic Type.
- App size and startup time on iOS are measured and within targets.

## Pitfalls
- Sharing UI before the team knows Compose well slows delivery; share logic first.
- Overusing `expect`/`actual` for whole classes makes code hard to follow; prefer interfaces.
- Ignoring iOS conventions makes the app feel foreign; test with iOS users early.
- Exposing suspend functions and Flows to Swift without a plan yields awkward APIs; design the Swift surface deliberately.
- Forgetting macOS runners in CI means iOS breakage is found late.
