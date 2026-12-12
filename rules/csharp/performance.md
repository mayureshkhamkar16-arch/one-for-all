# C#: performance
Load with rules/csharp.md when the task touches performance.

## Do
- Measure with BenchmarkDotNet (`[MemoryDiagnoser]`) before and after a change; compare mean and allocated bytes.
- Use `AsNoTracking()` on EF Core read queries and project with `Select` to the fields you need.
- Load related data on purpose with `Include` or a projection; enable `AsSplitQuery()` when several collections explode the row count.
- Page with `Skip`/`Take` on an indexed order, or keyset paging (`Where(x => x.Id > lastId)`) for deep pages.
- Use `ValueTask` for hot async paths that usually complete synchronously.
- Use `Span<T>`, `ReadOnlySpan<char>` and `stackalloc` for parsing without allocations.
- Rent large buffers from `ArrayPool<T>.Shared` and return them in `finally`.
- Use `StringBuilder` or `string.Create` for building strings in loops.
- Pre-size collections when the count is known: `new List<T>(count)`, `new Dictionary<K,V>(count)`.
- Cache with `IMemoryCache` or `HybridCache` (.NET 9) and set an expiry on every entry.
- Use `System.Text.Json` source generation (`JsonSerializerContext`) for hot serialization paths.
- Turn on response compression and output caching (`AddOutputCache`, .NET 7 or later) for cacheable endpoints.
- Use `ConfigureAwait(false)` in library code that has no synchronization context needs.

## Avoid
- `.Result` and `.Wait()` on tasks. They block threads and can deadlock; await instead.
- N plus 1 queries from lazy loading in a loop. Use `Include` or one projected query.
- LINQ in tight hot loops over arrays where a `for` loop avoids allocations of enumerators and closures.
- Exceptions for control flow. Use `TryParse` and `TryGetValue` patterns.
- Calling `ToList()` before filtering. Keep it `IQueryable` until the final materialization.

## Check
- `dotnet run -c Release --project bench -- --filter '*'` with BenchmarkDotNet shows the improvement.
- `dotnet-counters monitor --process-id <pid> System.Runtime` shows GC heap and allocation rate under load.
- EF Core logging (`LogTo(Console.WriteLine, LogLevel.Information)`) shows one query per request path, not one per row.
