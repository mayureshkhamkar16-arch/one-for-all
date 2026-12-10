---
description: Run OFA with the network off. Every script that reaches the public internet refuses while `OFA_OFFLINE=1` is set. Local file work, local Playwright targets, and localhost URLs stay available. Useful for sensitive code, flights, demos, or CI pipelines without egress.
---

Set it for the session:

```bash
export OFA_OFFLINE=1
```

Or for a single command:

```bash
OFA_OFFLINE=1 /ofa-build "signup page"
```

What refuses while offline: `research-streams`, `competitor-radar`, `legal-change-alerts`, every `integrations/*.py`, `reverse-engineer` on a remote URL, `qa-jury` on a remote URL, `visual-receipts` with a non-local URL.

What stays on: plan, build, audit, harden, verify, ship (minus posts), dsa, ledger, map, memory, gan, council, redteam, unslop, brag, diagram, doc, migration, cost, rollback, doctor, export. Every jury that reads a local artifact stays on.

Every stage receipt stamps `offline: true` while the flag is set so the audit trail stays honest.

Unset to go back online:

```bash
unset OFA_OFFLINE
```
