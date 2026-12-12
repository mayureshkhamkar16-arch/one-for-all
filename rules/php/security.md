# PHP: security
Load with rules/php.md when the task touches security.

## Do
- Use PDO prepared statements with `PDO::ATTR_EMULATE_PREPARES => false` and `PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION`.
- Escape output with `htmlspecialchars($s, ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8')`, or let the template engine auto-escape.
- Hash passwords with `password_hash($pw, PASSWORD_ARGON2ID)`; check with `password_verify` and upgrade with `password_needs_rehash`.
- Generate secrets with `bin2hex(random_bytes(32))` and integers with `random_int`.
- Compare tokens and HMACs with `hash_equals($known, $given)`.
- Harden sessions: `session.cookie_httponly=1`, `session.cookie_secure=1`, `session.cookie_samesite=Lax`, `session.use_strict_mode=1`.
- Call `session_regenerate_id(true)` on login and on privilege change.
- Decode input with `json_decode($raw, true, 512, JSON_THROW_ON_ERROR)` instead of `unserialize`.
- Uploads: check `is_uploaded_file`, detect type with `finfo_file`, store outside the web root under a random name.
- Run commands with `proc_open` and an array command (PHP 7.4 plus), or `escapeshellarg` every argument.
- Mark sensitive parameters with `#[\SensitiveParameter]` (8.2) so they never show in stack traces.
- Production php.ini: `display_errors=Off`, `expose_php=Off`, `allow_url_include=Off`.

## Avoid
- `md5` or `sha1` for passwords. Use `password_hash`.
- Loose `==` on hashes and tokens ("0e" magic strings). Use `hash_equals` or `===`.
- `extract($_POST)` and `$_REQUEST`. Read the exact superglobal key you need and validate it.
- `include` or `require` with a user-influenced path. Map input to an allowlist.
- `unserialize` on untrusted data. If unavoidable, pass `['allowed_classes' => false]`.
- `eval`, and `assert` with a string argument on PHP 7.

## Check
- `composer audit`
- `vendor/bin/psalm --taint-analysis`
- `vendor/bin/phpstan analyse --level=max src`
