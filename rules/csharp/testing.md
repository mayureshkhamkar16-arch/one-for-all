# C#: testing
Load with rules/csharp.md when the task touches testing.

## Do
- Use xUnit (or NUnit) with one test project per production project, named `<Project>.Tests`.
- Name tests `Method_Scenario_Expected`, for example `Withdraw_AmountAboveBalance_ThrowsInsufficientFunds`.
- Follow arrange, act, assert with a single behavior per test.
- Use `[Theory]` with `[InlineData]` or `[MemberData]` for input tables instead of copy-pasted facts.
- Make tests async end to end: `public async Task ...` and `await Assert.ThrowsAsync<T>(...)`.
- Mock only what you own at boundaries with NSubstitute or Moq; inject interfaces through the constructor.
- Inject `TimeProvider` (.NET 8 or later) and use `FakeTimeProvider` instead of `DateTime.Now`.
- Write API integration tests with `WebApplicationFactory<Program>` and override services in `ConfigureTestServices`.
- Run database tests against the real engine with Testcontainers (`Testcontainers.PostgreSql`, `Testcontainers.MsSql`), not the EF in-memory provider.
- Share expensive setup with `IClassFixture<T>` or `ICollectionFixture<T>` and implement `IAsyncLifetime` for async setup.
- Collect coverage with coverlet: `dotnet test --collect:"XPlat Code Coverage"`.
- Keep each unit test under about 100 ms; tag slow ones with `[Trait("Category", "Integration")]`.

## Avoid
- The EF Core in-memory provider for query tests. It skips SQL translation and constraints; use Testcontainers or SQLite in-memory at minimum.
- `Thread.Sleep` or `Task.Delay` in tests. Await the operation or advance `FakeTimeProvider`.
- `.Result` or `.Wait()` on tasks in tests. Use `async Task` tests.
- Static mutable state shared across tests. xUnit runs collections in parallel; keep state per test instance.
- Mocking `DbContext` or `HttpClient` directly. Use a real database or a stub `HttpMessageHandler`.

## Check
- `dotnet test --configuration Release` passes with no skipped tests left unexplained.
- `dotnet test --filter "Category!=Integration"` runs the fast suite in seconds.
- `dotnet test --collect:"XPlat Code Coverage"` then `reportgenerator -reports:**/coverage.cobertura.xml -targetdir:coverage` shows changed code covered.
