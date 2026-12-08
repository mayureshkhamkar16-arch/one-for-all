---
description: Narrow load. Loads only the references, agents, and scripts that match a topic. Saves tokens on focused work (seo only, legal only, dsa only).
---

Load `one-for-all` with a narrow scope.

Read the routing table in SKILL.md. For the topic given, load only the rows that match it. Everything else stays on disk.

Topics (examples, not exhaustive):

- `seo` - references/domains/seo-master.md, `seo-playbook` agent, `/ofa-live seo`.
- `legal` - references/09-legal-compliance.md, references/legal/<region>.md, `legal-compliance` agent.
- `dsa` - references/23-dsa.md, `dsa-coach` agent.
- `design` - references/04, 05, 28, domains/impeccable-design.md, domains/animation-emil.md, `design-master`.
- `security` - references/domains/security.md, `security-master`, reference 29 (7q gate).
- `motion` - references/06, domains/motion-design-pro.md, domains/animation-emil.md, `motion-master`.
- `legal-in` - references/legal/india.md plus 09.
- `marketing` - domains/growth-lifecycle-i18n.md, domains/seo-master.md, `growth-master`.
- `audit`, `plan`, `verify`, `ship` - the respective command and only the gates it needs.

The command does not change the installed skill; it only narrows what the orchestrator preloads for this session. Full capability returns on `/ofa-adhd` or any other command without `--only`.

Rules:

- Never load more than 4 references at once under `--only`.
- If the topic is unknown, list the available topic keys and stop.
- A follow-up that needs a different topic reloads that topic cleanly.

Args: $ARGUMENTS
