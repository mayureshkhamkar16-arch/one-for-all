---
description: Load the language rules that apply to the files you are changing (34 languages, with security, testing and performance topics) and review the diff like a native of that language.
---

Apply language rules to `$ARGUMENTS` (a task, file paths, or empty for the current diff).

1. Files: empty means `git diff --name-only HEAD` plus untracked files.
2. `python3 scripts/rules_pick.py "<task>" <files>` prints the rule files, most specific first; read only those.
3. Run the `language-reviewer` agent on the changed lines: non-idiomatic, unsafe or slow patterns, each with the exact idiomatic fix and the rule it breaks.
4. Report one table: file, line, rule, problem, fix. Apply fixes only after a yes.
