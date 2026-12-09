# Rules: Bash / shell

Load when the task touches Bash / shell. Apply on top of the field skill, never instead of it.

- Start with `set -euo pipefail`; set `IFS=$'\n\t'` when word-splitting matters.
- Quote every expansion: `"$var"`, `"$@"`. `[[ ]]` over `[ ]`. `$(...)` not backticks.
- Check commands exist and inputs are set before use; fail with a clear message and non-zero code.
- Never `curl | bash` untrusted URLs; never `rm -rf` a variable path without guarding it is non-empty.
- `mktemp` for temp files; trap-clean on exit. Prefer long flags in scripts for readability.
- Keep logic small; past ~50 lines or any real data handling, switch to Python.
