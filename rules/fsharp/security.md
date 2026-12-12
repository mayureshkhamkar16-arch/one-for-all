# F#: security
Load with rules/fsharp.md when the task touches security.

## Do
- Parameterise SQL: Dapper with an anonymous record of parameters, `SqlCommand.Parameters.AddWithValue`, or a typed SQL provider.
- Parse input into constrained types with private constructors and `create : string -> Result<Email, Error>`.
- Deserialise JSON with System.Text.Json plus `FSharp.SystemTextJson`, with size limits on request bodies.
- In Giraffe views, render user text with `encodedText`; reserve `rawText` for trusted markup.
- Generate secrets with `RandomNumberGenerator.GetBytes 32`.
- Compare tokens with `CryptographicOperations.FixedTimeEquals`.
- Hash passwords with ASP.NET Core Identity `PasswordHasher` or `Rfc2898DeriveBytes.Pbkdf2` with SHA256 and at least 600000 iterations.
- Load secrets from `dotnet user-secrets` in development and a vault or environment in production.
- Use `IHttpClientFactory` with explicit timeouts for outbound calls.
- Parse XML with `XmlReaderSettings(DtdProcessing = DtdProcessing.Prohibit)`.
- Start processes with `ProcessStartInfo.ArgumentList`, not a concatenated argument string.
- Require authentication on endpoints by default (Giraffe `requiresAuthentication`, or a fallback authorization policy).

## Avoid
- Building SQL with `sprintf` or string interpolation.
- `rawText` with user content.
- `BinaryFormatter` (removed in .NET 9) or any type-embedding deserialiser on untrusted data.
- Returning exception messages from `failwith` to clients.
- Secrets in `appsettings.json` committed to the repo.

## Check
- `dotnet list package --vulnerable --include-transitive`
- `dotnet build -warnaserror`
- `grep -rn "rawText\|sprintf \"SELECT" src/` and review each hit.
