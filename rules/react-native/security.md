# React Native: security
Load with rules/react-native.md when the task touches security.

## Do
- Assume the JS bundle is readable; keep API secrets on a backend and call it.
- Store tokens with `expo-secure-store` or `react-native-keychain`, never `AsyncStorage`.
- Use HTTPS only: keep iOS App Transport Security on and set `android:usesCleartextTraffic="false"`.
- Pin certificates where the threat model needs it: Android `network_security_config.xml` `<pin-set>`, iOS `NSPinnedDomains`.
- Use OAuth with PKCE (`expo-auth-session`) and verified universal links or Android App Links for redirects.
- Validate every deep link parameter before navigating or acting.
- In `react-native-webview`, set `originWhitelist`, filter with `onShouldStartLoadWithRequest`, and disable JavaScript for untrusted pages.
- Set `android:exported` explicitly on every activity, service and receiver.
- Set `android:allowBackup="false"` when local data is sensitive.
- Request only the permissions the feature uses, at the moment it needs them.
- Sign over-the-air updates (EAS Update code signing) and reject unsigned bundles.
- Strip `console.*` from release builds with `babel-plugin-transform-remove-console`.

## Avoid
- API keys in `app.json`, `.env` files bundled into JS, or source.
- Custom URL schemes for auth callbacks without PKCE.
- Logging tokens or PII.
- Treating Hermes bytecode or minification as protection.

## Check
- Build a release APK, unzip it and `grep -r "sk_live\|secret" assets/` finds nothing.
- Scan the release build with MobSF.
- `npm audit --omit=dev --audit-level=high`
