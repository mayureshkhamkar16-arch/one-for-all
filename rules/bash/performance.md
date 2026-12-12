# Bash: performance
Load with rules/bash.md when the task touches performance.

## Do
- Use parameter expansion instead of forking a process: `${path##*/}` for basename, `${path%/*}` for dirname, `${file%.*}` to drop an extension, `${s//old/new}` to replace.
- Use `(( ))` for arithmetic instead of `expr` or `bc` for integers.
- Read a file with `$(< file)` instead of `$(cat file)`.
- Process a whole file with one `awk`, `sed` or `grep` call instead of a `while read` loop that spawns a tool per line.
- Batch `find` actions with `-exec cmd {} +` instead of `-exec cmd {} \;`.
- Run independent work in parallel with `xargs -0 -P "$(nproc)" -n 1` or background jobs plus `wait`.
- Use `printf -v var '%s' "$x"` to format into a variable without a subshell.
- Use associative arrays (`declare -A seen`) for lookups instead of grepping a file in a loop.
- Set `LC_ALL=C` for `sort`, `grep` and `uniq` on ASCII data; byte comparison is much faster than locale collation.
- Use `grep -F` for fixed strings and `grep -m 1` when one match is enough.
- Use `sort -u` instead of `sort | uniq`.
- Measure before and after with `hyperfine` or `time`; keep the change only if the number moves.

## Avoid
- `cat file | while read ...`. Redirect with `done < file`; the loop then also runs in the current shell, so its variables survive.
- `for f in $(ls *.txt)`. Use the glob `for f in *.txt` with `shopt -s nullglob`.
- Calling `date`, `basename` or `sed` inside a tight loop. Hoist the call or use expansion.
- Polling with `sleep 0.1` in a loop. Use `inotifywait`, `wait`, or a longer interval with a deadline.
- Tuning a shell loop that handles millions of rows. Move that work to `awk` or Python.

## Check
- `hyperfine --warmup 3 './script.sh sample.txt'` shows the gain on a realistic input.
- `strace -f -c -e trace=execve ./script.sh sample.txt` shows the process count dropped.
- `PS4='+ $EPOCHREALTIME ' bash -x ./script.sh sample.txt 2> trace.log` (bash 5 or later) finds the slow lines.
