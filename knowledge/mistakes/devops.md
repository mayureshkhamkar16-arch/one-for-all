# Curated mistakes: devops

Seed entries from widely reported industry practice (tag REPORTED). The master brain verifies and extends them per task. Format: references/22-master-brain.md.

- title: Unpinned third-party CI actions and images | why:  | avoid: Pin by commit SHA or digest | check: Workflow lint | source: industry practice, verify | tag: REPORTED | date: 2026-11-25
- title: Secrets echoed in CI logs | why:  | avoid: Masked secrets, OIDC instead of long-lived keys | check: Search logs for secret patterns | source: industry practice, verify | tag: REPORTED | date: 2026-11-25
- title: Deploy without a tested rollback | why:  | avoid: Written rollback and a rehearsal | check: Rollback drill in staging | source: industry practice, verify | tag: REPORTED | date: 2026-11-25
- title: Backups never restored | why:  | avoid: Scheduled restore tests | check: Restore record with date | source: industry practice, verify | tag: REPORTED | date: 2026-11-25
- title: Long DNS TTL during cutover | why:  | avoid: Lower TTL days before | check: Check TTL before the window | source: industry practice, verify | tag: REPORTED | date: 2026-11-25
- title: Certificates expire silently | why:  | avoid: Auto-renew plus expiry alerts | check: Alert fires at 21 days | source: industry practice, verify | tag: REPORTED | date: 2026-11-25
- title: Wildcard IAM permissions | why:  | avoid: Least privilege roles | check: Policy analyzer clean | source: industry practice, verify | tag: REPORTED | date: 2026-11-25
