# Scala: testing
Load with rules/scala.md when the task touches testing.

## Do
- Use munit or ScalaTest consistently; run focused suites with `sbt "testOnly *UserServiceSuite"`.
- Write ScalaCheck properties (`forAll`, or munit-scalacheck) for codecs, parsers and pure logic.
- Test cats-effect code with munit-cats-effect `CatsEffectSuite` and control time with `TestControl`.
- Test ZIO code with ZIO Test (`assertTrue`) and `TestClock`.
- Test http4s routes in memory: `routes.orNotFound.run(Request[IO](Method.GET, uri"/items"))`.
- Use fakes built from service traits instead of mocking libraries.
- Run integration tests against real services with testcontainers-scala.
- Round-trip every JSON codec in a property test.
- Fork tests when they need isolation: `Test / fork := true`.
- Measure coverage with sbt-scoverage and set `coverageMinimumStmtTotal`.
- Cross-test supported Scala versions with `sbt +test`.

## Avoid
- `Thread.sleep` in tests. Use virtual time.
- `Await.result` with `Duration.Inf`.
- Mockito-style mocks of Scala traits.
- Shared mutable fixtures across suites.

## Check
- `sbt coverage test coverageReport`
- `sbt +test`
- `sbt scalafmtCheckAll`
