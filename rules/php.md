# Rules: PHP (8.x, PHP/MySQL on Hostinger/cPanel)

Load when the task touches PHP. Apply on top of the field skill, never instead of it.

- Target the host's real PHP (8.1+ on Hostinger); declare `declare(strict_types=1);` at top of every file.
- PDO with prepared statements only; never interpolate into SQL. Set `PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION` and `PDO::ATTR_EMULATE_PREPARES => false`.
- Escape on output: `htmlspecialchars($s, ENT_QUOTES|ENT_SUBSTITUTE, 'UTF-8')`. Never echo raw request data.
- Passwords: `password_hash`/`password_verify` (bcrypt/argon2id). Never md5/sha1 for auth.
- Sessions: `session.cookie_httponly=1`, `cookie_secure=1`, `cookie_samesite=Lax`, regenerate id on login.
- CSRF token on every state-changing POST; verify with `hash_equals`.
- File uploads: validate MIME by content (finfo), random server name, store outside webroot, never trust the client extension.
- Config and secrets from env (`getenv`), not committed. Keep `.env` out of webroot and VCS.
- Errors: log server-side, never `display_errors=On` in prod; return a generic message.
- Timezone and money: store UTC; money as integer paise/cents, never float.
