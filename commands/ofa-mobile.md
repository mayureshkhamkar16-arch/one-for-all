---
description: Build, review or ship a mobile app: Swift, Kotlin, Flutter, React Native or Expo, with device matrix, offline-first data, MASVS security and store-review readiness.
---

Run the `mobile-master` agent on `$ARGUMENTS` (an app idea, a feature, a repo path, or "store review").

1. Detect the stack and target OS versions; state the device matrix (small phone, large phone, tablet, oldest supported OS).
2. Build or review: navigation, offline-first data and sync, permissions asked in context, accessibility (Dynamic Type, TalkBack, VoiceOver).
3. Security per OWASP MASVS: secure storage, certificate handling, no secrets in the bundle.
4. Release: signing, CI build, App Store and Google Play review checklist with the current policy items.
5. Report what was run on which simulator or device, and what was only reviewed.
