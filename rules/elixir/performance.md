# Elixir: performance
Load with rules/elixir.md when the task touches performance.

## Do
- Benchmark with Benchee and profile with `mix profile.eprof` or `mix profile.fprof`.
- Inspect live systems with `:observer.start()`, Phoenix LiveDashboard and `:recon`.
- Cache read-heavy shared data in ETS with `read_concurrency: true`; use `:persistent_term` for rarely changing config.
- Partition hot GenServers with `PartitionSupervisor` or shard by key.
- Watch `Process.info(pid, :message_queue_len)` for overloaded processes.
- Process collections concurrently with `Task.async_stream(items, fun, max_concurrency: n, timeout: ms)`.
- Stream large data with `Stream` and `Repo.stream` inside a transaction.
- Select only needed columns in Ecto and batch writes with `Repo.insert_all`.
- Build output as iodata instead of concatenating binaries.
- Use LiveView `stream/3` for large or growing lists.
- Size the Ecto `pool_size` against database limits.

## Avoid
- Appending with `++` in loops. Prepend and reverse.
- `length/1` on large lists where `match?([_ | _], list)` suffices.
- One GenServer funnelling all traffic.
- Repeated `Enum` passes over huge lists. Compose with `Stream` and run once.

## Check
- `mix profile.eprof -e "MyApp.Report.run()"`
- `mix run bench/report_bench.exs` with Benchee.
- LiveDashboard processes page sorted by message queue length and memory.
