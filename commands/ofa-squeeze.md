---
description: Compress large tool output (logs, JSON, traces) before it enters context; errors and security lines stay verbatim. Also shows which token savers are installed.
---

Token economy per reference 56.

- `/ofa-squeeze <file>`: run `python3 scripts/token_saver.py squeeze <file> --stats` and read only the squeezed output.
- `/ofa-squeeze detect`: run `python3 scripts/token_saver.py detect --project .` and report installed savers and bundled fallbacks.
- `/ofa-squeeze plan`: run `python3 scripts/token_saver.py plan` and follow the stage map for the rest of the session.

Never squeeze code you will edit, legal text, or security findings before triage. Deliverables stay full quality.
