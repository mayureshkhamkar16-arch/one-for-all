---
name: dotnet-service
description: Build a production ASP.NET Core service with minimal APIs or controllers, validation, EF Core, auth, health checks and observability; use for .NET backends.
category: backend
triggers: [asp.net core, dotnet api, minimal api, ef core, c# backend, dotnet service, .net web api]
agents: [backend-data-master, api-contract, observability-watchdog]
---
# ASP.NET Core service

An ASP.NET Core API on a current LTS .NET release with typed config, validated input, EF Core persistence, consistent errors and production telemetry.

## When to use
- Building a new HTTP API in C# on .NET 8 or later.
- Hardening an existing ASP.NET Core service for production.
- Choosing between minimal APIs and controllers.

## Steps
1. Create with `dotnet new webapi -n Orders` on an LTS SDK; enable `<Nullable>enable</Nullable>` and `<TreatWarningsAsErrors>true</TreatWarningsAsErrors>` in the project file.
2. Use minimal APIs with route groups for small services, controllers for large ones; keep handlers thin and call application services.
```csharp
var orders = app.MapGroup("/orders").RequireAuthorization();
orders.MapPost("/", async (CreateOrder body, IOrderService svc, CancellationToken ct) =>
    TypedResults.Created($"/orders/{(await svc.Create(body, ct)).Id}"));
```
3. Register dependencies in `Program.cs` with correct lifetimes: `AddScoped` for DbContext-using services, `AddSingleton` only for thread-safe stateless types. Never inject scoped into singleton.
4. Typed options: `builder.Services.AddOptions<PaymentOptions>().Bind(builder.Configuration.GetSection("Payment")).ValidateDataAnnotations().ValidateOnStart();`. Secrets from env, user-secrets in dev, or a vault.
5. Validation with DataAnnotations or FluentValidation; return 400 with `ValidationProblem`.
6. Errors: `builder.Services.AddProblemDetails()` and `app.UseExceptionHandler()`; implement `IExceptionHandler` to map domain exceptions to status codes.
7. EF Core: `AddDbContext<AppDb>(o => o.UseNpgsql(cs))` or the relevant provider; migrations with `dotnet ef migrations add Init` and apply via a migration bundle (`dotnet ef migrations bundle`) or a deploy job, not at app start in multi-replica setups. Use `AsNoTracking()` for reads and projections with `Select`.
8. Pass `CancellationToken` through every async call; never use `.Result` or `.Wait()`.
9. Outbound HTTP with `IHttpClientFactory` (typed clients) plus resilience handlers (`Microsoft.Extensions.Http.Resilience`, `AddStandardResilienceHandler()`).
10. Auth with `AddAuthentication().AddJwtBearer(...)` validating issuer, audience and lifetime; authorization policies via `AddAuthorization` and `RequireAuthorization("orders.write")`.
11. Health checks: `AddHealthChecks().AddDbContextCheck<AppDb>()` and `MapHealthChecks("/healthz")`; telemetry with OpenTelemetry (`AddOpenTelemetry().WithTracing(...).WithMetrics(...)`).
12. Publish with `dotnet publish -c Release`, run in a non-root container image, and set `ASPNETCORE_ENVIRONMENT=Production`.

## Checks (done when)
- Build has zero warnings with nullable enabled.
- Invalid input returns 400 problem details; unhandled errors return 500 without stack traces.
- Options validate on start, so missing config fails fast.
- No sync-over-async calls; cancellation tokens flow to EF and HTTP calls.
- Health endpoint and traces are visible in the target environment.

## Pitfalls
- Captive dependencies: a singleton holding a scoped DbContext, causing threading bugs.
- Creating `new HttpClient()` per request and exhausting sockets.
- Running `Database.Migrate()` on startup from every replica concurrently.
- Returning EF entities directly, causing over-posting and cycles in JSON.
- Leaving the developer exception page enabled outside Development.
