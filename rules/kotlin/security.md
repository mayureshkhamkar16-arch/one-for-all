# Kotlin: security
Load with rules/kotlin.md when the task touches security.

## Do
- Validate every request DTO at the boundary: Ktor `RequestValidation` plugin, or `@Valid` with Jakarta constraints in Spring (use `@field:NotBlank` so the annotation lands on the field).
- Query with bound parameters: Exposed DSL, jOOQ, Spring Data, or `PreparedStatement.setString`; never string templates in SQL.
- Deserialize with kotlinx.serialization into concrete `@Serializable` classes, and keep `ignoreUnknownKeys` off unless the API needs it.
- Hash passwords with bcrypt or Argon2 (for example Spring Security `Argon2PasswordEncoder` or a vetted library), never plain SHA-256.
- Generate tokens with `java.security.SecureRandom`; `kotlin.random.Random` is not cryptographically secure.
- Compare secrets with `MessageDigest.isEqual(a, b)` to avoid timing leaks.
- In Ktor, install `Authentication` with `jwt { verifier(...) ; validate { ... } }` and wrap protected routes in `authenticate { }`.
- On Android, store secrets with the Android Keystore and use `EncryptedSharedPreferences` or a Keystore-backed key for local encryption.
- On Android, set `android:usesCleartextTraffic="false"`, use a Network Security Config, and mark components `android:exported="false"` unless they must be public.
- Enable R8 for release builds (`isMinifyEnabled = true`) to shrink and obfuscate the APK.
- Keep secrets out of `BuildConfig` fields and resources; anything shipped in the app can be extracted.
- Load server secrets from environment variables or a secret manager, and keep them out of logs.

## Avoid
- `!!` on values parsed from requests. A crafted request then causes a 500; validate and return 400.
- Java serialization (`ObjectInputStream`) for untrusted data. Use kotlinx.serialization or Jackson with concrete types.
- Accepting all certificates with a custom `X509TrustManager`. Fix the CA or use certificate pinning with OkHttp `CertificatePinner`.
- `WebView` with `setJavaScriptEnabled(true)` and `addJavascriptInterface` on untrusted content. Restrict loaded URLs.
- Logging tokens or personal data with `Log.d` or `println`. Strip debug logs in release builds.

## Check
- `./gradlew dependencyCheckAnalyze` (OWASP plugin) or `osv-scanner --lockfile=gradle.lockfile` reports no high CVEs.
- `./gradlew lint` on Android shows no security category errors (for example `TrustAllX509TrustManager`, `ExportedReceiver`).
- An integration test calls protected routes without a token and with a wrong role and gets 401 and 403.
