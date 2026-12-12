---
name: react-native-release
description: Ships React Native apps to the App Store and Google Play with signed builds, versioning, staged rollouts and over-the-air update rules.
category: frontend
triggers: [react native release, eas build, app store submit, play store release, testflight, ota update, app signing]
agents: [mobile-master, devops-master, ci-pipeline]
---
# Releasing React Native Apps

You get a repeatable pipeline that builds signed binaries, bumps versions, ships to testers, rolls out gradually, and uses over-the-air updates only within store rules.

## When to use
- First release of a React Native or Expo app to the stores.
- Releases are manual, error-prone, or tied to one person's laptop.
- Setting up over-the-air JavaScript updates.
- A bad release needs a safe rollback plan.

## Steps
1. Pick a build path: EAS Build for Expo projects (`eas build --platform ios` and `--platform android`), or Fastlane lanes with Xcode and Gradle for bare projects.
2. Manage signing centrally: iOS distribution certificates and provisioning profiles via EAS credentials or Fastlane match; Android upload key in CI secrets with Play App Signing enabled. Never commit keystores or passwords; read them from env as `<KEYSTORE_PASSWORD>`.
3. Version consistently: a user-facing version (semver) plus a build number that always increases (iOS `CFBundleVersion`, Android `versionCode`). Automate the bump in CI.
4. Define build profiles: development, preview (internal testers), production. Keep environment values per profile and never ship debug flags.
5. Distribute to testers: TestFlight for iOS, an internal or closed testing track on Google Play. Run a smoke checklist on real devices.
6. Prepare store metadata: screenshots per device size, privacy details (App Store privacy labels, Play Data safety form), age rating, and support URL.
7. Submit with `eas submit` or Fastlane `deliver` and `supply`, or upload through the store consoles.
8. Roll out gradually: phased release on the App Store and a staged rollout percentage on Google Play. Watch crash-free sessions and ANR rates before expanding.
9. Over-the-air updates (EAS Update or similar): ship only JavaScript and asset fixes compatible with the installed native runtime; set a `runtimeVersion` policy so updates never reach incompatible binaries. Native changes require a new store build.
10. Wire crash reporting with source maps and dSYMs uploaded per build so stack traces are readable.
11. Write a rollback plan: halt the staged rollout, republish the previous OTA update, and prepare a hotfix build.

## Checks (done when)
- A release builds from CI on a clean machine with no local credentials.
- Build numbers increase monotonically and match the git tag.
- Testers receive builds through TestFlight and a Play testing track.
- Crash reports show symbolicated stack traces for the release.
- OTA updates are restricted by runtime version and tested on a production-like build.

## Pitfalls
- Losing the Android upload key without Play App Signing locks you out of updates; enroll and back up keys securely.
- Shipping native code changes over the air crashes older binaries; bump the runtime version.
- Using OTA to change app purpose or add major features can violate store policies; keep OTA for fixes and small updates.
- Forgetting to upload dSYMs or source maps makes crashes unreadable.
- Expanding a rollout before checking crash and ANR metrics spreads a bad build to everyone.
