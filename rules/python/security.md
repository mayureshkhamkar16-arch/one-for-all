# Python: security
Load with rules/python.md when the task touches security.

## Do
- Bind SQL parameters: `cur.execute("SELECT * FROM users WHERE id = %s", (user_id,))` or SQLAlchemy `text(":id")` with params. Never build SQL with f-strings.
- Run processes with an argv list: `subprocess.run(["git", "log", ref], check=True, timeout=30)`. No `shell=True` when any part comes from input.
- Generate tokens with `secrets.token_urlsafe(32)` and compare them with `secrets.compare_digest(a, b)`.
- Hash passwords with `argon2-cffi` (`PasswordHasher().hash(pw)`) or `bcrypt`; call `check_needs_rehash` on login.
- Parse YAML with `yaml.safe_load`; parse untrusted XML with `defusedxml.ElementTree`.
- Resolve user paths against a base and refuse escapes: `p = (base / name).resolve(); if not p.is_relative_to(base): raise`.
- Extract archives with `tarfile.extractall(path, filter="data")` (3.12, backported to recent 3.8 to 3.11 patches); check every zip member name.
- Pass `timeout=` to every `requests` or `httpx` call and keep TLS verification on.
- Turn on Jinja2 autoescape: `Environment(autoescape=select_autoescape())`. Never wrap input in `Markup()`.
- Load secrets from the environment or a secret manager; fail at startup when a required key is missing, never fall back to a default.
- Before fetching a user-supplied URL, resolve the host and reject private ranges with `ipaddress.ip_address(addr).is_private`.
- Pin dependencies with hashes: `uv pip compile --generate-hashes requirements.in`.

## Avoid
- `assert` for auth or input checks: asserts vanish under `python -O`. Raise an exception instead.
- `pickle.loads`, `marshal.loads`, `eval` or `exec` on untrusted data. Use JSON plus a schema, or `ast.literal_eval` for literals.
- `hashlib.md5` or `sha1` for anything security related. Use `hmac.new(key, msg, "sha256")` for MACs.
- `tempfile.mktemp()`: it races. Use `tempfile.mkstemp()` or `NamedTemporaryFile`.
- `random` for tokens or IDs: it is predictable. Use `secrets`.
- Logging request headers or bodies that carry tokens. Redact before logging.

## Check
- `bandit -r src -ll` reports medium and high findings.
- `ruff check --select S .` runs the flake8-bandit rule set in CI.
- `pip-audit -r requirements.txt` fails on known vulnerable pins.
