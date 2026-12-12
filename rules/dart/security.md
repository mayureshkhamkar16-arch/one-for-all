# Dart: security
Load with rules/dart.md when the task touches security.

## Do
- Store tokens and keys with `flutter_secure_storage` (Keychain on iOS, Keystore-backed on Android), never in `shared_preferences`.
- Keep API secrets out of the app binary. Anything compiled in, including `--dart-define` values, can be extracted; put secrets behind your backend.
- Use HTTPS only. Keep Android `android:usesCleartextTraffic="false"` and iOS App Transport Security on.
- Pin certificates for high-risk APIs by creating a `SecurityContext` with your CA and passing it to `HttpClient(context: ctx)`.
- Validate and parse all JSON into typed models (`json_serializable` or `freezed`) and reject unexpected shapes.
- Validate deep links and route parameters before acting on them; never trust ids from a URI without a server check.
- Build release apps with `flutter build apk --obfuscate --split-debug-info=build/symbols` (and the same flags for `ipa`) to make reverse engineering harder.
- Use `Random.secure()` for tokens, nonces and ids; `Random()` is not cryptographically secure.
- Use the `crypto` package for hashing and `cryptography` or platform APIs for encryption; never write your own cipher.
- Keep `SQLite` queries parameterized: `db.rawQuery('SELECT * FROM t WHERE id = ?', [id])` with sqflite or drift.
- Clear sensitive data from memory and storage on logout, and set `FLAG_SECURE` on Android screens that show secrets.
- Request only the permissions you use, and request them at the moment they are needed with `permission_handler`.

## Avoid
- `badCertificateCallback = (cert, host, port) => true`. It disables TLS; fix the certificate or pin it.
- Logging tokens or personal data with `print` or `debugPrint`. Use a logger that is stripped or filtered in release.
- Building SQL with string interpolation (`'... WHERE name = "$name"'`). Use `?` placeholders.
- Loading untrusted HTML into a `WebView` with JavaScript enabled. Restrict to your domains with a navigation delegate.
- Trusting client-side checks for paid features or roles. Enforce them on the server.

## Check
- `dart pub outdated` and `osv-scanner --lockfile=pubspec.lock` show no known vulnerable packages.
- `grep -rn "badCertificateCallback\|shared_preferences.*token" lib/` returns nothing unsafe.
- Unzip the release APK and run `strings` on `libapp.so`; no API keys or secret URLs appear.
