# Scala: security
Load with rules/scala.md when the task touches security.

## Do
- Use doobie's `sql"... where id = $id"` interpolator, which binds parameters; or Slick queries; or JDBC `PreparedStatement`.
- Decode JSON with circe or jsoniter-scala into case classes and validate into opaque types.
- Cap request body sizes in the HTTP server before decoding.
- Generate secrets with `java.security.SecureRandom`; compare digests with `java.security.MessageDigest.isEqual`.
- Hash passwords with Argon2 or bcrypt from a maintained library (Bouncy Castle, Password4j).
- Enable Play's `CSRFFilter`, `SecurityHeadersFilter` and `AllowedHostsFilter`; in http4s add `CSRF` and a strict `CORS` policy.
- Parse XML with DTDs and external entities disabled on the underlying parser factory.
- Run processes with `scala.sys.process.Process(Seq("cmd", arg))`, never a single interpolated string.
- Read secrets from the environment through HOCON (`key = ${?ENV_NAME}`) and never commit them.
- Redact sensitive fields in `toString` and logs with a wrapper type.
- Configure Pekko or Akka serialization with Jackson or protobuf serializers, never Java serialization.
- Scan dependencies in CI with the OWASP sbt plugin or an SBOM scanner.

## Avoid
- `Fragment.const` with user input.
- `asInstanceOf` on parsed data.
- `ObjectInputStream` on untrusted bytes.
- `.get` on `Option` or `Try` built from input.

## Check
- `sbt dependencyCheck` with the sbt-dependency-check plugin.
- `sbt "scalafixAll --check"`
- `grep -rn "Fragment.const\|ObjectInputStream" src/` and review each hit.
