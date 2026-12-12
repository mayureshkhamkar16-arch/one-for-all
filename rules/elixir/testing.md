# Elixir: testing
Load with rules/elixir.md when the task touches testing.

## Do
- Use `use ExUnit.Case, async: true` wherever tests share no global state.
- Isolate database tests with `Ecto.Adapters.SQL.Sandbox` through the generated `DataCase` and `ConnCase`.
- Assert with pattern matches: `assert {:ok, %User{email: ^email}} = Accounts.register(attrs)`.
- Define mocks for behaviours with `Mox.defmock(MyApp.MockMailer, for: MyApp.Mailer)`; add `setup :verify_on_exit!`.
- Test LiveViews with `Phoenix.LiveViewTest`: `live(conn, ~p"/items")`, `render_click`, `render_submit`.
- Stub HTTP with `Req.Test.stub/2` or Bypass.
- Start processes under the test supervisor with `start_supervised!/1`.
- Wait for messages with `assert_receive msg, 500` instead of sleeping.
- Write properties with StreamData: `check all x <- integer() do ... end`.
- Run examples in docs with `doctest MyModule`.
- Capture expected log output with `ExUnit.CaptureLog`.
- Tag slow or external tests (`@tag :integration`) and exclude them by default.

## Avoid
- `Process.sleep` to wait for async work.
- Globally named processes in async tests.
- Mocking modules without a behaviour.
- Marking every case `async: false` by default.

## Check
- `mix test --warnings-as-errors --cover`
- `mix test --failed` after a red run, and `mix test --repeat-until-failure 50` (Elixir 1.17 or later) for flaky tests.
- `mix credo --strict`
