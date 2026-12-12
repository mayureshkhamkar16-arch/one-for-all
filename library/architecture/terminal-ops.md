---
name: terminal-ops
description: Runs shell commands and scripts safely with strict modes, dry runs, timeouts, logging and guarded destructive actions; use for any operational terminal work.
category: architecture
triggers: [shell script, bash, terminal, command line, safe script, destructive command, long running command, ops commands]
agents: [devops-master, runbook-generator, debug-loop]
---
# Operate safely in the terminal

Commands and scripts that fail loudly, can be previewed before they change anything, never hang forever, and leave a log of what they did.

## When to use
- Writing a shell script for deploys, maintenance or data fixes.
- Running destructive commands (delete, move, truncate, force push) on real systems.
- Running long jobs over SSH or in CI.
- Pasting commands from docs or runbooks into a production shell.

## Steps
1. Start every bash script with strict mode and a safe field separator:
   ```bash
   #!/usr/bin/env bash
   set -euo pipefail
   IFS=$'\n\t'
   ```
2. Quote every variable (`"$file"`), use `--` before user-supplied paths, and use arrays for argument lists.
3. Check with `shellcheck script.sh` before running or committing; fix all warnings or document why one is ignored.
4. Add a dry-run mode: a `DRY_RUN=1` variable that prints the commands instead of executing them. Run dry first, read the output, then run for real.
5. Guard destructive steps:
   - Refuse empty or root paths: `[[ -n "$dir" && "$dir" != "/" ]] || exit 1`.
   - Show what will be affected (`ls`, row count with `SELECT count(*)` before `DELETE`).
   - Require explicit confirmation or a `--yes` flag for production targets.
   - Print the target environment and host in the prompt.
6. Prefer reversible operations: move to a trash or backup location instead of deleting; take a snapshot or backup before data changes; use transactions for SQL fixes and check results before `COMMIT`.
7. Bound runtime with `timeout 300 <command>` and set connect timeouts on network tools.
8. Long-running jobs over SSH run inside `tmux` or `screen`, or under the scheduler or job runner, so a dropped connection does not kill them.
9. Log: `exec > >(tee -a "run-$(date +%Y%m%dT%H%M%S).log") 2>&1` at the top of operational scripts, and print each major step with a timestamp.
10. Use `trap 'cleanup' EXIT` to remove temp files (created with `mktemp`) and release locks on any exit.
11. Never pass secrets as command-line arguments (they appear in process lists and shell history); read them from env vars or files with restricted permissions.

## Checks (done when)
- The script passes `shellcheck` with no unexplained warnings.
- A dry run prints the exact actions without changing anything.
- Destructive steps refuse empty paths and require confirmation for production.
- Every network or long call has a timeout.
- A log file records each step and its outcome.

## Pitfalls
- `rm -rf "$DIR/"` with an unset variable: strict mode plus explicit non-empty checks prevent it.
- `set -e` ignored inside pipelines or conditionals: add `pipefail` and check critical exit codes explicitly.
- Running a command in the wrong environment: print and confirm the target before acting.
- Copy-pasting multi-line commands with hidden characters: paste into an editor first, then run.
- Secrets in shell history: use env vars or files, and avoid `echo "$SECRET"`.
