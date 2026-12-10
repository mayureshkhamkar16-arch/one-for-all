---
description: Run the code-review-jury (6 dev personas) on a PR diff, commit range, or file path. Returns verdict with line-level findings and suggested commit sequence.
---

Load `agents/code-review-jury.md` and `references/41-council-framework.md`. Run the jury on the target the user named.

Audience weighting per the change type (security-sensitive, performance-critical, new public API, refactor, greenfield).

S1 findings (data loss, security, payment, legal) block merge.
