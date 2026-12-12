---
description: Remove an API, feature, flag or column without breaking users: replacement first, migration guide, incremental migration, expand and contract schema changes, then removal.
---

Run the `deprecation-planner` agent on `$ARGUMENTS` (what to remove).

1. Decide: deprecate or keep; advisory or compulsory. Find every consumer (code search, logs, API analytics).
2. Ship the replacement first and prove it with tests.
3. Announce: migration guide, deprecation headers or warnings, a dated removal plan.
4. Migrate consumers one at a time (strangler, adapter or flag). Schema: expand, backfill, switch reads, contract.
5. Remove only when usage is zero for the agreed window; report the evidence.
