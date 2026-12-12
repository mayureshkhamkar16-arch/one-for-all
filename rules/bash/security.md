# Bash: security
Load with rules/bash.md when the task touches security.

## Do
- Start every script with `set -euo pipefail` and add `shopt -s inherit_errexit` (bash 4.4 or later) so failures inside `$(...)` also stop the script.
- Quote every expansion: `"$var"`, `"$@"`, `"${arr[@]}"`. An unquoted path with a space or glob is a bug and often a hole.
- Put `--` before untrusted arguments: `rm -- "$file"`, `grep -- "$pattern" "$file"`, so a value like `-rf` is never parsed as a flag.
- Validate input against an allow list before using it in a path or command: `[[ $name =~ ^[A-Za-z0-9._-]+$ ]] || die "bad name"`.
- Build commands as arrays, never strings: `cmd=(rsync -a -- "$src" "$dst"); "${cmd[@]}"`.
- Guard destructive paths with `${VAR:?}`: `rm -rf -- "${BUILD_DIR:?}/out"` aborts when the variable is empty.
- Create temp files with `mktemp` or `mktemp -d` and remove them with `trap 'rm -rf -- "$tmp"' EXIT`.
- Set `umask 077` before writing keys, tokens or any file that holds a secret.
- Keep secrets out of argv, where `ps` shows them; read them from a file or env and pass headers with `curl --header @"$header_file"` (curl 7.55 or later).
- Pin `PATH` at the top of scripts run by cron, sudo or systemd: `PATH=/usr/local/bin:/usr/bin:/bin`.
- Use `IFS= read -r line` for all input and `printf '%s\n' "$value"` instead of `echo` for untrusted data.
- Verify downloads before running them: `curl --fail --location --output pkg.tgz "$url"` then `echo "$sha  pkg.tgz" | sha256sum --check -`.

## Avoid
- `curl ... | bash` from any URL. Download to a file, verify the checksum or signature, then run it.
- `eval "$input"` or `bash -c "$string"` built from user data. Use arrays and `case` dispatch instead.
- Predictable temp names such as `/tmp/job.$$`. Use `mktemp`, which creates the file with mode 600.
- `set -x` around lines that touch tokens. Wrap them in `set +x` and `set -x`, or never trace in production.
- `chmod 777` or `chmod -R 777` to fix a permission error. Grant the narrowest mode, such as 750 for dirs and 640 for files.
- Parsing `ls` output. Use globs or `find ... -print0 | xargs -0`.

## Check
- `shellcheck --severity=warning scripts/*.sh` reports no findings.
- `grep -rnE '\beval\b|curl[^|]*\|[[:space:]]*(ba)?sh' scripts/` returns nothing.
- `bash -n script.sh` passes, and running the script with an empty required variable exits non-zero before touching any file.
