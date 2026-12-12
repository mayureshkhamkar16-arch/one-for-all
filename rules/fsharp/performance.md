# F#: performance
Load with rules/fsharp.md when the task touches performance.

## Do
- Benchmark with BenchmarkDotNet and `[<MemoryDiagnoser>]`, built in Release.
- Profile with `dotnet-trace` and watch live counters with `dotnet-counters`.
- Use arrays and `Array.Parallel.map` for numeric and hot loops.
- Materialise a `Seq` once when it is enumerated more than once.
- Use `[<Struct>]` records and unions and `ValueOption` for small, short-lived values.
- Use `inline` for small generic numeric functions.
- Use `Span<'T>` and `ReadOnlySpan<'T>` for parsing without allocation.
- Prefer `task { }` over `async { }` on hot server paths.
- Use `Dictionary` and `HashSet` from the BCL for large mutable lookups in hot code, behind a pure interface.
- Write recursive loops tail-recursive with an accumulator.
- Build strings with `StringBuilder` or `String.concat`.

## Avoid
- `@` or `List.append` inside loops. Prepend and reverse, or use an array.
- `sprintf` in hot paths. Use interpolated strings or `String.Format`.
- Structural equality on large records in hot comparisons. Compare keys or use `[<ReferenceEquality>]`.
- Closures allocated per iteration in tight loops.

## Check
- `dotnet run -c Release --project bench -- --filter '*'`
- `dotnet-counters monitor -p <pid> --counters System.Runtime`
- `dotnet-trace collect -p <pid> --profile cpu-sampling`
