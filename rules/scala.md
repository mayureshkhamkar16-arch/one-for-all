# Rules: Scala 3

Load when the task touches Scala. Apply on top of the field skill, never instead of it.

- Scala 3.3 LTS or newer on new work; Scala 2.13 only on legacy. Build with sbt, Mill or scala-cli; pin the JDK (17 or 21 LTS).
- Compile with `-Wunused:all` and `-Werror` (Scala 3 flags); `scalafmt` and `scalafix` on every PR.
- Immutable case classes and `enum` ADTs; match exhaustively.
- `Option`, `Either` and error ADTs instead of null and exceptions in domain code.
- Opaque types for validated primitives; extension methods instead of implicit conversions.
- One effect system per service: cats-effect `IO` or ZIO; `Future` only at legacy edges with an explicit `ExecutionContext`.
- `given` and `using` for type classes; derive codecs with `derives`.
- Resources acquired with `Resource` or `Using` so they always release.
- No `null`, no `var` in domain code, no `.get` on `Option` or `Try`.
- Tests with munit or ScalaTest; properties with ScalaCheck.
