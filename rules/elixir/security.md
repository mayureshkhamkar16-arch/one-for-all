# Elixir: security
Load with rules/elixir.md when the task touches security.

## Do
- Query through Ecto with pinned values (`where: u.email == ^email`); for raw SQL use `Repo.query(sql, [param])`.
- `cast/3` only the fields a user may set and validate them in the changeset.
- Convert strings to atoms only with `String.to_existing_atom/1` or an explicit map.
- Keep `:protect_from_forgery` and `:put_secure_browser_headers` in the browser pipeline.
- Let HEEx escape output; call `raw/1` only on trusted, sanitised HTML.
- In LiveView, authorize in `mount` (or an `on_mount` hook) and again in every `handle_event`; clients can send any event.
- Compare tokens with `Plug.Crypto.secure_compare/2`; generate them with `:crypto.strong_rand_bytes(32)`.
- Hash passwords with `argon2_elixir` or `bcrypt_elixir`; start from `mix phx.gen.auth`.
- Read secrets in `config/runtime.exs` with `System.fetch_env!/1`.
- Run commands with `System.cmd(cmd, args)` using an argument list.
- Rate-limit login and expensive endpoints (for example Hammer or the proxy).
- Use `Plug.Parsers` `:length` to cap request bodies.

## Avoid
- `String.to_atom/1` on input: atoms are never garbage collected and the table fills.
- `:erlang.binary_to_term/1` on untrusted data; at minimum pass `[:safe]`, better use JSON.
- `Code.eval_string` on anything user influenced.
- Trusting LiveView assigns or hidden form fields for authorization.

## Check
- `mix sobelow --exit medium`
- `mix deps.audit`
- `mix hex.audit`
