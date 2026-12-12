# Elixir: patterns
Load with rules/elixir.md when the task touches patterns.

## Do
- Dispatch with multiple function clauses and guards instead of nested conditionals.
- Chain fallible steps with `with` and handle failures in its `else`.
- Return `{:ok, value}` or `{:error, reason}`; offer bang variants that raise.
- Group domain functions in Phoenix contexts with a small public API.
- Define behaviours with `@callback` for swappable adapters and select them from config.
- Build supervision trees with explicit restart strategies; use `DynamicSupervisor` and `Registry` for runtime processes.
- Use `Task.Supervisor.async_nolink` for fire-and-observe work.
- Declare structs with `@enforce_keys` and typespecs.
- Use protocols for polymorphism across data types.
- Wrap multi-step writes in `Ecto.Multi` and run them with `Repo.transaction`.
- Schedule work with Oban or `Process.send_after`, not sleeping loops.
- Emit `:telemetry` events at boundaries.

## Avoid
- GenServers around pure functions; they serialise calls for no gain.
- Deeply nested `case` statements. Use `with` or function clauses.
- `try/rescue` for expected errors.
- Macros where a function works.
- Calling `Repo` from controllers or LiveViews.

## Check
- `mix credo --strict`
- `mix dialyzer`
- `mix format --check-formatted`
