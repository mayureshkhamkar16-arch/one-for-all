# Bash: testing
Load with rules/bash.md when the task touches testing.

## Do
- Use bats-core. Put tests in `test/*.bats` and name each case for the behavior: `@test "exits 2 when no input file is given" { ... }`.
- Call the code under test with `run`, then assert on `$status`, `$output` and `${lines[0]}`.
- Load bats-support and bats-assert and use `assert_success`, `assert_failure`, `assert_output --partial "msg"` and `assert_line`.
- Use `run -2 ./script.sh` (bats 1.5 or later) to assert the exact exit code in one step.
- Use `run --separate-stderr` (bats 1.5 or later) so errors in `$stderr` are checked apart from stdout.
- Make scripts sourceable: end with `if [[ "${BASH_SOURCE[0]}" == "$0" ]]; then main "$@"; fi` so tests can `source` and call single functions.
- Write files only under `$BATS_TEST_TMPDIR`, which bats creates and cleans per test.
- Stub external commands by writing fake executables to `$BATS_TEST_TMPDIR/bin` and prepending it: `PATH="$BATS_TEST_TMPDIR/bin:$PATH"`.
- Cover hostile input: names with spaces, newlines, a leading dash, empty strings and missing files.
- Test every exit path: success, usage error (2), runtime failure (1), and that cleanup traps ran.
- Run the suite on the oldest bash you support; macOS still ships bash 3.2 at `/bin/bash`.
- Emit machine-readable results in CI with `bats --formatter junit test/` or `bats --tap test/`.

## Avoid
- Tests that touch the real home dir, network or system paths. Point the script at `$BATS_TEST_TMPDIR` and stub the network tool.
- Asserting only the exit code. Also assert the message, so a wrong failure does not pass.
- Tests that depend on run order or on state left by an earlier test. Build state in `setup` and tear it down in `teardown`.
- `sleep 2` to wait for a background job. Poll for the condition with a bounded loop or use `wait "$pid"`.
- Logic only reachable by running the whole script. Move it into functions that tests can source.

## Check
- `bats --recursive test/` passes locally and in CI.
- `shellcheck scripts/*.sh test/*.bats` is clean (shellcheck understands the bats shebang).
- `kcov --include-path=./scripts coverage/ bats test/` shows every branch of the changed functions executed.
