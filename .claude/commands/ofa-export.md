---
description: Export this session's .ofa/ folder as a sanitized tarball for sharing or handoff. Secrets redacted; secret-pattern files skipped.
---

Run `python3 scripts/session_export.py --out session.tar.gz [--include-receipts]`.

Default skips receipts (they can carry diff content). Add `--include-receipts` only when sharing with a trusted teammate.
