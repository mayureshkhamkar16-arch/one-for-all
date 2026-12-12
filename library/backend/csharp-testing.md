---
name: csharp-testing
description: Test C# and ASP.NET Core code with xUnit, test doubles, WebApplicationFactory, Testcontainers and coverage; use when adding or fixing .NET tests.
category: backend
triggers: [xunit, c# tests, dotnet test, webapplicationfactory, nunit, mstest, testcontainers dotnet]
agents: [tdd-loop, test-swarm]
---
# C# and .NET testing

A .NET test suite with fast unit tests, realistic API integration tests through the in-memory host and real databases in containers.

## When to use
- Adding tests to C# libraries or ASP.NET Core services.
- Writing integration tests for HTTP endpoints.
- Replacing the EF Core in-memory provider with real database tests.

## Steps
1. Create test projects with `dotnet new xunit -n Orders.Tests` (NUnit or MSTest work the same way); reference the project under test and run `dotnet test`.
2. Name tests by behavior: `Create_Rejects_ZeroQuantity`. Arrange, act, assert in that order.
3. Data-driven tests with `[Theory]` and `[InlineData]` or `[MemberData]`.
4. Test doubles at boundaries using a mocking library the team already uses (Moq, NSubstitute or FakeItEasy) or hand-written fakes. Inject `TimeProvider` (built into .NET 8+) and use a fake time provider in tests instead of `DateTime.UtcNow`.
5. API integration tests with `WebApplicationFactory<Program>` from `Microsoft.AspNetCore.Mvc.Testing`:
```csharp
public class OrdersApiTests(WebApplicationFactory<Program> factory) : IClassFixture<WebApplicationFactory<Program>>
{
    [Fact]
    public async Task Post_ZeroQty_Returns400()
    {
        var client = factory.CreateClient();
        var res = await client.PostAsJsonAsync("/orders", new { sku = "A1", qty = 0 });
        Assert.Equal(HttpStatusCode.BadRequest, res.StatusCode);
    }
}
```
6. Add `public partial class Program {}` when using top-level statements so the factory can reference `Program`.
7. Override services in `WithWebHostBuilder(b => b.ConfigureTestServices(s => ...))`, for example to swap external clients or add a test auth handler.
8. Use Testcontainers for .NET for the real database engine; avoid the EF Core in-memory provider for anything involving queries or constraints.
9. Reset DB state between tests with transactions or a reset tool such as Respawn.
10. Coverage with `dotnet test --collect:"XPlat Code Coverage"` and a report generator; publish TRX or JUnit results in CI.
11. Use `IAsyncLifetime` for async setup and teardown in xUnit fixtures.

## Checks (done when)
- Each endpoint has integration tests for success, validation error, auth failure and not found.
- Database tests run against the production engine in a container.
- No tests depend on wall-clock time or test execution order.
- `dotnet test` passes locally and in CI with results published.
- New bug fixes include a regression test.

## Pitfalls
- EF Core in-memory provider hiding SQL translation errors and constraint violations.
- `async void` test methods, which the runner cannot await; return `Task`.
- Shared static state between xUnit test classes running in parallel.
- Using `.Result` in tests, causing deadlocks in some contexts.
- Over-mocking `DbContext` instead of testing with a real database.
