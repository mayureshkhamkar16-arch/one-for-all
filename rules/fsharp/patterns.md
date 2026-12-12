# F#: patterns
Load with rules/fsharp.md when the task touches patterns.

## Do
- Model domains with discriminated unions and records; make invalid combinations impossible to construct.
- Wrap primitives in single-case unions with a private constructor and a `create` function.
- Chain fallible steps with `Result.bind` or the `result { }` computation expression from FsToolkit.ErrorHandling.
- Pipe data through small functions with `|>`.
- Update records with `{ order with Status = Shipped }`.
- Use active patterns to make parsing and matching readable.
- Match exhaustively; never add a catch-all `| _ ->` to silence new cases.
- Use units of measure (`[<Measure>] type kg`) for physical quantities.
- Mark modules and unions `[<RequireQualifiedAccess>]` when names would clash.
- Use `List` for small immutable data, `Array` for indexed or numeric work, `Seq` for lazy streams.
- Order files so domain types come first and composition roots last.
- Compose dependencies at the edge with partial application.

## Avoid
- Classes with mutable fields ported line by line from C#.
- `Option.get` and `.Value`. Match or use `Option.defaultValue`.
- Exceptions for control flow.
- Custom operators nobody can search for.
- Files over about 400 lines. Split by concept.

## Check
- `dotnet build -warnaserror`
- `dotnet fantomas --check .`
- `dotnet fsharplint lint MyProject.fsproj`
