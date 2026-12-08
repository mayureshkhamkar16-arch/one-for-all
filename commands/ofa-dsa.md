---
description: Run the DSA coach - pick the data structure and algorithm, write the complexity line, flag complexity bombs in existing code.
---

Load `one-for-all`. Invoke `dsa-coach`.

Modes:

- With a problem statement (a module spec, a system-design-with-scale target, a batch job to size) → produce input shape, time/space target, structure pick, pattern pick, the complexity comment, and the test triad (happy / empty / max-n). No code until the complexity line is written.
- With a file path or diff → grep the smells list from `references/23-dsa.md` (`in list`, repeated sort in loop, regex compiled in loop, N+1, nested loops over the same `n`, `select *` then filter, etc.). Return each with a one-line fix.
- With an SLA or `n` bound → recommend the structure and algorithm that hit the budget.

Output: JSON report at `reports/dsa-<unix_ts>.json`. Receipt.

Target or problem: $ARGUMENTS
