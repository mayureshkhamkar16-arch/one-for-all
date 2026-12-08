---
description: Write a professional document from a template (BRD, PRD, SRS, HLD, LLD, ADR, RFC, Runbook, Postmortem, API, Release notes, Onboarding).
---

Load `one-for-all`. Follow `references/34-professional-docs.md`. Invoke `docs-master`.

Steps:

1. Identify the doc type from the first word of the argument (brd, prd, srs, hld, lld, adr, rfc, runbook, postmortem, api, release, onboarding). If ambiguous, ask once.
2. Open the template in reference 34. Load the matching diagrams from reference 33 for the type (HLD gets context + container; LLD gets component + class + sequence; etc.).
3. Collect inputs from the repo: `understand-anything` graph, `archify` map, DESIGN.md, DECISIONS log.
4. Fill the template. Every section stays under 300 lines; the diagram source goes inline.
5. Write the doc to `docs/<YYYY-MM-DD>-<slug>-<type>.md`. ADRs go to `docs/adr/NNNN-slug.md`. RFCs to `docs/rfc/NNNN-slug.md`.
6. Add owner and reviewer. Add status (draft by default).
7. Receipt.

Args: $ARGUMENTS
