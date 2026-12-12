# Rules: Elixir and Phoenix

Load when the task touches Elixir. Apply on top of the field skill, never instead of it.

- Elixir 1.16 plus on Erlang/OTP 26 plus; Phoenix 1.7 plus. Versions pinned in `.tool-versions` or `mise.toml`.
- `mix format --check-formatted`, `mix credo --strict`, `mix dialyzer` and `mix compile --warnings-as-errors` on every PR.
- Pattern match in function heads; `with` for multi-step happy paths; tagged tuples `{:ok, value}` and `{:error, reason}`.
- Let it crash: supervise every process; recovery belongs to the supervisor.
- GenServers only for state or concurrency; pure logic lives in plain modules.
- Phoenix contexts are the boundary; controllers and LiveViews call contexts, never `Repo` directly.
- Ecto: changesets with explicit `cast` fields, `preload` to avoid N plus 1, `Ecto.Multi` for multi-step writes.
- `@spec` on public functions and `@type` for domain types.
- Background work with Oban; telemetry events on the critical path.
- ExUnit with `async: true` where safe, Mox for behaviours, StreamData for properties.
