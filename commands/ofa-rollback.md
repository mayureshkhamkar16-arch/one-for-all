---
description: Undo file changes made in an OFA session using the receipts log. --last for the latest session, --dry-run to preview.
---

Run `python3 scripts/rollback.py --session <id>` or `--last`. Pass `--dry-run` first to see what would change.

Reads `.ofa/receipts/<session>/*.json`, reverses each file change (restores `before` or deletes files that didn't exist before).

Hard rule: never runs without a git clean working tree or without the user's confirmation after `--dry-run`.
