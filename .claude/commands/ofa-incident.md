---
description: Enter INCIDENT mode - contain, preserve evidence, rotate secrets, then recover. security-master leads alone first.
---

Load `one-for-all`. Enter INCIDENT mode. `security-master` leads; no other specialist until CONTAIN is done.

Phases (do not skip or reorder):

1. **CONTAIN** - isolate affected systems, revoke active sessions, disable compromised accounts, block IOCs at the edge. Do NOT reboot or wipe yet.
2. **PRESERVE** - snapshot disks, pull logs (last 30 days min), save memory of affected hosts if available. Hash and store evidence out-of-band.
3. **ROTATE** - every secret the attacker could have touched: API keys, DB passwords, signing keys, OAuth client secrets, IAM access keys, webhooks, CI/CD tokens. Document what rotated and when.
4. **ASSESS** - what did they access, what did they exfiltrate, what did they change. Build a timeline.
5. **RECOVER** - rebuild from known-good images, restore data, re-enable services behind stricter guards.
6. **REPORT** - breach notification per `references/09-legal-compliance.md` (DPDP in India, GDPR in EU, state laws in US); status page; stakeholder comms.
7. **POSTMORTEM** - blameless, root-cause 5-whys, action items with owners.

Receipt at every phase. Never say "resolved" without evidence from logs.

Target or alert: $ARGUMENTS
