# Perl: security
Load with rules/perl.md when the task touches security.

## Do
- Use DBI placeholders: `$dbh->prepare('SELECT * FROM users WHERE id = ?')` then `$sth->execute($id)`.
- Connect with `RaiseError => 1, AutoCommit => 1` so failures cannot pass silently.
- Open files with three arguments: `open(my $fh, '<', $path)`.
- Run commands in list form: `system($cmd, @args)` or `IPC::Run3`; never interpolate into a shell string.
- Run scripts that handle untrusted input under taint mode (`perl -T`) and untaint only through anchored regex captures.
- Anchor validation regexes with `\A` and `\z`, not `^` and `$`, which allow a trailing newline.
- Escape HTML with `HTML::Entities::encode_entities` or the template engine's escaping (Mojolicious `<%= %>`, Template Toolkit `| html`).
- Generate secrets with `Crypt::URandom` or `Crypt::PRNG`; never `rand`.
- Hash passwords with `Crypt::Argon2` (`argon2id_pass`, `argon2_verify`).
- Load YAML with `YAML::XS` and `$YAML::XS::LoadBlessed = 0`.
- Set `$ENV{PATH}` explicitly before running commands under taint.
- Limit input length before applying complex regexes.

## Avoid
- Two-argument `open`: a leading or trailing pipe in the name runs a command.
- Backticks or `qx` with interpolated input.
- `eval $string` or the `/ee` modifier on input.
- `Storable::thaw` or `retrieve` on untrusted data.
- Comparing secrets with `eq` in timing-sensitive code. Use a constant-time compare such as `String::Compare::ConstantTime`.

## Check
- `perlcritic --theme security lib bin`
- `perl -T -c bin/script.pl`
- `cpan-audit deps .`
