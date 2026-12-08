# Curated mistakes: ai

Seed entries from widely reported industry practice (tag REPORTED). The master brain verifies and extends them per task. Format: references/22-master-brain.md.

- title: Shipping RAG without evals | why:  | avoid: Golden set and CI gate | check: Eval run attached to release | source: industry practice, verify | tag: REPORTED | date: 2026-11-25
- title: Retrieval ignores user permissions | why:  | avoid: Filter by ACL before retrieval | check: Cross-tenant query test | source: industry practice, verify | tag: REPORTED | date: 2026-11-25
- title: Following instructions found in retrieved text | why:  | avoid: Treat as data, constrain tools | check: Injection test set | source: industry practice, verify | tag: REPORTED | date: 2026-11-25
- title: Unbounded agent loops and spend | why:  | avoid: Step and cost limits | check: Budget exhaustion test | source: industry practice, verify | tag: REPORTED | date: 2026-11-25
- title: Uncalibrated LLM judge | why:  | avoid: Compare with human labels | check: Agreement score recorded | source: industry practice, verify | tag: REPORTED | date: 2026-11-25
- title: Prompt or model changes without regression runs | why:  | avoid: Version and gate | check: Diff of eval scores | source: industry practice, verify | tag: REPORTED | date: 2026-11-25
- title: Personal data in prompts and logs | why:  | avoid: Redact, minimize, retention limits | check: Log sample review | source: industry practice, verify | tag: REPORTED | date: 2026-11-25
