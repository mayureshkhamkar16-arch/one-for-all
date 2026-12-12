---
name: backups-and-restore
description: Designs encrypted, immutable, regularly restore-tested backups for databases, files and configs; use when setting up or auditing data protection.
category: devops
triggers: [backup, restore, pg_dump, point in time recovery, 3-2-1 backup, restic, snapshot, immutable backup, backup test]
agents: [devops-master, backend-data-master, runbook-generator]
---
# Backups That Actually Restore

Every important dataset has automated, encrypted, off-site and immutable backups, and restores are tested on a schedule with measured times.

## When to use
- Launching any service that stores user or business data.
- Backups exist but nobody has restored from them recently.
- Planning for ransomware, accidental deletion or region loss.

## Steps
1. Inventory data: databases, object storage, file shares, secrets store, infrastructure state, and config not in git. Assign each an owner, RPO (max data loss) and RTO (max downtime).
2. Follow 3-2-1-1: 3 copies, 2 media or services, 1 off-site (other region or provider), 1 immutable or offline.
3. Databases: enable continuous archiving for point-in-time recovery (managed PITR, or WAL archiving with pgBackRest or WAL-G for PostgreSQL, binlog-based for MySQL). Add logical dumps for portability:
```bash
pg_dump -Fc -d "$DATABASE_URL" -f app-$(date +%F).dump
pg_restore -l app-YYYY-MM-DD.dump > /dev/null   # verifies the archive is readable
```
4. Files and servers: use a deduplicating, encrypting tool such as restic or Borg; run `restic check` regularly and prune with an explicit retention policy (for example 7 daily, 4 weekly, 12 monthly).
5. Make at least one copy immutable: object lock in compliance or governance mode, or a vault lock, with retention longer than the time an intruder might stay undetected.
6. Encrypt backups with keys stored separately from the backup location; keep a sealed offline copy of the key recovery material.
7. Use a separate account or project for backup storage with write-only credentials from production, so a compromised prod cannot delete backups.
8. Monitor: alert when a backup job fails, when the newest backup is older than the RPO, or when size changes sharply.
9. Restore test monthly for critical data: restore to an isolated environment, run integrity checks and row counts, time it, record results.
10. Write a restore runbook per data store with exact commands, credentials location and expected durations.

## Checks (done when)
- Each dataset has a documented RPO, RTO, owner and backup location.
- The last restore test is under 31 days old and met the RTO.
- Production credentials cannot delete or overwrite backups (tested with a denied delete).
- An alert fires when a scheduled backup is missed.
- Backups are encrypted and the key can be recovered without production access.

## Pitfalls
- Snapshots in the same account and region as the source are lost with it; copy off-site.
- Backing up a live database by copying files without its consistent snapshot method produces corrupt backups.
- Retention shorter than detection time means ransomware or silent corruption is already in every copy.
- Never testing restore; many teams learn backups were empty only during an incident.
- Forgetting non-database state: uploaded files, secrets store, DNS and identity provider config.
