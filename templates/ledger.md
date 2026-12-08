# Ledger: mistakes, surprises, rules (append-only; newest at bottom)
Format: `DATE | project | what went wrong/surprised | root cause | RULE (never again) | check added`
Promote any rule that repeats twice into references/03-metacognition.md section K and the relevant checklist.

2026-10-17 | seed | AI output often invents library props/versions and skips reduced-motion + cleanup | trusting memory over docs; building effects before fundamentals | Check docs/types before using an API; every animation ships with reduced-motion + cleanup | G1, G4, 06 §7
2026-10-17 | seed | Forms that only send email lose leads | no persistence layer | Save to DB first, then notify | 01b §15, G7
