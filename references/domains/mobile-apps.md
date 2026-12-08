# Mobile apps: native, cross-platform and store release

All volatile requirements (target API levels, review rules, fees, tester counts, privacy forms) change often. Check current official pages at release time (UC-03) and log differences as skill patches.

## 1. Stack decision
| Option | Pick when | Watch out |
|---|---|---|
| Native (Swift with SwiftUI, Kotlin with Compose) | deepest platform features, best performance, platform-specific UX, long-lived product | two codebases and two teams |
| Flutter | one codebase, custom UI, strong tooling | larger binaries, platform look needs care |
| React Native with Expo | team already knows React, fast iteration, over-the-air updates for JS | native modules and upgrades need discipline |
| PWA or Capacitor wrapper | content or form apps, low budget | limited background and device features; store acceptance of thin wrappers is not guaranteed |
Default: choose the cheapest option that meets the feature list; list required device features first (camera, BLE, background location, widgets, payments).

## 2. Architecture rules
- Layers: UI, state, domain, data. Unidirectional data flow. Offline-first for lists and forms: local store, sync queue, conflict policy.
- Auth: OAuth with PKCE or provider SDKs; tokens in Keychain or Keystore, never in plain preferences or logs; refresh and revoke flows; biometric unlock as convenience, not as the only factor.
- Networking: timeouts, retry with backoff and jitter, idempotency keys for writes, TLS only, certificate pinning only with an update path.
- Push: APNs and FCM through one service; topic and token hygiene; notification permission asked in context, not at first launch.
- Deep links: universal links and app links with verified association files.
- Remote config and feature flags; a force-update gate and a kill switch for risky features.
- Observability: crash reporting, ANR and hang tracking, structured logs without personal data, performance traces for cold start and key screens.

## 3. Quality bars
- Device matrix: smallest supported phone to large tablet, foldables, portrait and landscape, split screen; iOS versions and Android API range chosen from analytics.
- Performance budgets: cold start, scroll jank, memory, battery, app size. Test on a low-end Android device, not only flagships.
- Accessibility: VoiceOver and TalkBack labels, dynamic type or font scale up to 200 percent, touch targets (about 44 pt on iOS, 48 dp on Android), contrast, reduce motion.
- Security: OWASP MASVS as the checklist; no secrets in the binary; code shrinking and obfuscation on Android release builds; jailbreak or root detection is a signal, not a guarantee.
- Tests: unit, snapshot or screenshot, UI automation (XCUITest, Espresso, Maestro), device farm runs, accessibility scanner.

## 4. Release pipeline
1. CI builds signed artifacts (Android App Bundle, iOS archive) with secrets from the CI vault; versions and build numbers automated (Fastlane, EAS or platform tooling).
2. Internal testing: TestFlight and Play internal track. Then closed or external testing, then staged rollout with crash and ANR gates, and a rollback plan (halt rollout, hotfix build, remote kill switch).
3. Store listing assets: icon, screenshots per device class, localized text, privacy policy URL, support URL, age rating questionnaire.
4. Privacy disclosures: Apple privacy nutrition label and privacy manifest with required-reason APIs; Google Play Data safety form. They must match the SDKs actually shipped; audit every SDK.
5. Account deletion: in-app path and a web path if the app lets users create accounts.
6. Payments: digital goods usually must use the store's billing; physical goods and services can use external processors; check current rules and regional exceptions before designing monetization.
7. Developer accounts: Apple Developer Program (annual fee), Google Play Console (one-time fee).
8. VERIFIED 2026-11-25 (Google Play Help, developer.android.com/google/play/requirements/target-sdk): from 31 Aug 2026 new apps and updates must target Android 16 (API 36); existing apps must target at least Android 15 (API 35) to stay discoverable to new users on newer Android versions; Wear OS and Automotive need API 35; an extension to 1 Nov 2026 existed for eligible developers. Re-check each August.
9. VERIFIED 2026-11-25 (Google Play Help, support.google.com/googleplay/android-developer/answer/14151465): personal developer accounts created after 13 Nov 2023 must run a closed test with at least 12 testers opted in continuously for 14 days before applying for production access. Organization accounts are outside this rule per the sources reviewed; confirm before relying on it.
10. VERIFIED 2026-11-25 (Apple App Review Help, guideline 5.1.1(v)): apps that support account creation must let users initiate account deletion inside the app; apps with Sign in with Apple must revoke tokens through the Sign in with Apple REST API. Enforced since 30 June 2022.

## 5. Typical rejection causes (check before submit)
Crashes or broken flows on reviewer devices; demo account missing or login blocked; placeholder content; links to missing pages; misleading metadata or screenshots; permission requests without a clear purpose string; undeclared data collection; third-party login without the required alternatives (verify current rule); no account deletion; copycat or minimal-functionality wrappers; unsupported target API level on Android.

## 6. Gates
G1 build reproducible from clean checkout; G2 device matrix passed; G4 screen-reader pass; G5 MASVS-based review; G8 privacy forms match SDK audit; G11 crash reporting and rollback proven; store-readiness checklist signed.
