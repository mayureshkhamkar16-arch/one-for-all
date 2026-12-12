# Bash: patterns
Load with rules/bash.md when the task touches patterns.

## Do
- Fixed layout: shebang `#!/usr/bin/env bash`, `set -euo pipefail`, constants, functions, then `main "$@"` as the last line.
- Declare every function variable with `local` and every constant with `readonly`.
- Parse options with `getopts` (short flags) or a `while (( $# )); do case "$1" in ... esac; done` loop for long flags.
- Provide `usage()` and exit 2 on bad arguments, 1 on runtime failure, 0 on success.
- Send logs and errors to stderr: `log() { printf '%s %s\n' "$(date -u +%FT%TZ)" "$*" >&2; }` and `die() { log "ERROR: $*"; exit 1; }`.
- Keep stdout for data so the script composes in pipes.
- Use `${VAR:-default}` for optional settings and `${VAR:?VAR is required}` for required ones.
- Check dependencies once at start: `command -v jq >/dev/null || die "jq is required"`.
- Read lines with `while IFS= read -r line; do ...; done < "$file"` and NUL-separated names with `read -r -d ''`.
- Load whole files into arrays with `mapfile -t rows < "$file"` (bash 4 or later).
- Register one cleanup function with `trap cleanup EXIT`.
- Make steps idempotent: `mkdir -p`, `ln -sfn`, and test before create so a rerun is safe.
- Use `[[ ]]` for tests and `(( ))` for arithmetic.

## Avoid
- Global variables mutated by several functions. Pass arguments and print results captured with `$(...)`.
- Parsing JSON or YAML with `grep` and `sed`. Use `jq -r '.field'` or `yq`.
- Backticks. Use `$(...)`, which nests and reads clearly.
- Mixing `function name {` and `name() {`. Pick `name() {` everywhere.
- One script that grows past about 200 lines or needs real data structures. Rewrite it in Python.

## Check
- `shellcheck -x script.sh` is clean, including sourced files.
- `shfmt -d -i 2 -ci .` prints no diff.
- `./script.sh --help` exits 0, an unknown flag exits 2, and running it twice in a row gives the same end state.
