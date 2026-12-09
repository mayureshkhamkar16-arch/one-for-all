# Rules: Ruby / Rails

Load when the task touches Ruby / Rails. Apply on top of the field skill, never instead of it.

- Strong parameters for all mass assignment; never trust params. Parameterised queries / AR, no string SQL.
- Keep controllers thin, models fat-but-focused; extract service objects for workflows.
- Handle nil explicitly (`&.`, `fetch` with default); avoid rescuing `Exception` (use `StandardError`).
- N+1: use `includes`/`preload`; add DB indexes for lookups. Background heavy work (ActiveJob).
- Escape output in views (Rails auto-escapes; do not `html_safe` untrusted strings).
