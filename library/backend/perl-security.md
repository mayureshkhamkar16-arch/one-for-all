---
name: perl-security
description: Secure Perl code with taint mode, safe system calls, DBI placeholders, input validation and safe file handling; use when auditing or hardening Perl apps.
category: backend
triggers: [perl security, taint mode, perl injection, dbi placeholders, perl audit, secure perl]
agents: [security-master, code-review-jury]
---
# Perl security hardening

Perl programs that treat outside input as untrusted, never pass it to a shell or SQL unescaped and fail safely.

## When to use
- Auditing legacy Perl CGI scripts, cron jobs or services.
- Before exposing a Perl tool to user input or the network.
- After a finding involving command or SQL injection in Perl.

## Steps
1. Enable taint mode for scripts that handle external input: run with `perl -T` (or `#!/usr/bin/perl -T`). Tainted data cannot reach `system`, `open` for write or `exec` until it is untainted through a regex capture.
2. Untaint with a strict allowlist regex, never `(.*)`:
```perl
my ($id) = $input =~ /\A([0-9]{1,10})\z/ or die "bad id";
```
3. Clean the environment under taint: set `$ENV{PATH} = '/usr/bin:/bin';` and delete `@ENV{qw(IFS CDPATH ENV BASH_ENV)}`.
4. Never call the shell with interpolated strings. Use the list form `system('convert', $in, $out) == 0 or die`, or `IPC::Run3` or `IPC::Open3` with argument arrays. Avoid backticks with variables.
5. Always three-argument `open` with explicit mode; reject paths containing `..` or absolute paths when they come from users; resolve and check they stay inside an allowed base directory.
6. SQL through DBI placeholders only: `$dbh->prepare('SELECT * FROM users WHERE id = ?')->execute($id)`. Set `RaiseError => 1` and `AutoCommit` intentionally.
7. Escape HTML output with `HTML::Entities::encode_entities` or a template engine with auto-escape on (Mojolicious templates escape `<%= %>` by default).
8. Avoid string `eval`, `Storable` `thaw` on untrusted data, and regexes built from user input; if a pattern needs user text, quote it with `\Q...\E`.
9. Use cryptographic randomness (`Crypt::URandom` or `/dev/urandom` reads) for tokens; never `rand()`.
10. Create temp files with `File::Temp` (`tempfile(UNLINK => 1)`) instead of predictable names in `/tmp`.
11. Scan dependencies against known advisories with a CPAN security audit tool where available, and keep Perl and modules patched.

## Checks (done when)
- Scripts handling external input run under `-T` without taint errors.
- `grep -rnE 'system\s*\(\s*"|qx' lib bin` and a search for backtick commands show no interpolated shell calls.
- All SQL uses placeholders.
- No two-argument `open`, no string `eval` on input.
- Temp files and tokens use safe modules.

## Pitfalls
- Untainting with `/(.*)/`, which defeats taint mode.
- `open(my $fh, $file)` where `$file` can start with `|` or end with `|`, executing commands.
- Regex denial of service from nested quantifiers on user input; anchor and simplify patterns.
- Logging secrets from `%ENV` or request params during debugging.
- Trusting `$ENV{REMOTE_USER}` or headers set by clients when no proxy enforces them.
