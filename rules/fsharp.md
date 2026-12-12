# Rules: F# (.NET 8 plus)

Load when the task touches F#. Apply on top of the field skill, never instead of it.

- F# 8 plus on .NET 8 LTS or newer. `<TreatWarningsAsErrors>true</TreatWarningsAsErrors>`; incomplete matches (FS0025) are errors.
- Format with Fantomas (`dotnet fantomas`) and lint with FSharpLint on every PR.
- Make illegal states unrepresentable: discriminated unions, records, single-case unions with validated constructors.
- `Option` instead of null; convert .NET nulls at the boundary with `Option.ofObj`.
- Expected failures return `Result<'T, 'Error>`; exceptions only for bugs and infrastructure faults.
- Immutable records and collections by default; `mutable` only in local, measured hot paths.
- Functions in modules, data in types; mind compile order in the `.fsproj`.
- `task { }` for ASP.NET Core and .NET interop; `async { }` where cancellation composition matters.
- Dependencies passed as function parameters or records of functions, not service locators.
- Tests with Expecto or xUnit, properties with FsCheck.
