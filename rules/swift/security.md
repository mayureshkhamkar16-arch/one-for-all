# Swift: security
Load with rules/swift.md when the task touches security.

## Do
- Store tokens in the Keychain with `kSecAttrAccessibleWhenUnlockedThisDeviceOnly`.
- Gate high-value items with `SecAccessControlCreateWithFlags` and `.biometryCurrentSet`.
- Use CryptoKit: `AES.GCM` for encryption, `HMAC<SHA256>` for MACs, `SHA256` for digests.
- Get random bytes with `SecRandomCopyBytes` or `SymmetricKey(size: .bits256)`.
- Keep App Transport Security on; add narrow exceptions per domain only.
- Pin certificates with `NSPinnedDomains` in Info.plist or in `URLSessionDelegate` trust evaluation.
- Write sensitive files with `data.write(to: url, options: .completeFileProtection)`.
- Log with `Logger` and mark dynamic values private: `logger.info("user \(id, privacy: .private)")`.
- Validate every deep link and universal link parameter before acting on it.
- Decode archives with `NSKeyedUnarchiver.unarchivedObject(ofClass:from:)` and `NSSecureCoding`, or use `Codable`.
- In `WKWebView`, validate the frame origin in `WKScriptMessageHandler` and disable JavaScript for untrusted content.
- Ship an accurate `PrivacyInfo.xcprivacy` manifest.

## Avoid
- Secrets in `UserDefaults`, Info.plist or source. Fetch them from your backend.
- `NSAllowsArbitraryLoads = true`.
- `print` of tokens or PII. Release builds still log.
- `try!` and force unwraps on data from the network.
- Custom crypto. Use CryptoKit primitives.

## Check
- `plutil -p Info.plist | grep -A3 NSAppTransportSecurity`
- `codesign -d --entitlements - MyApp.app` lists only needed entitlements.
- `swiftlint --strict` with `force_try` and `force_unwrapping` enabled.
