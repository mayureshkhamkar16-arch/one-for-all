---
name: gdpr-data-subject-requests
description: Builds a process and tooling to handle GDPR data subject requests for access, erasure, correction and portability on time, with similar regimes noted.
category: security
triggers: [gdpr dsar, data subject request, right to erasure, right of access, data portability, delete my data, privacy request, dsr workflow]
agents: [legal-compliance, backend-data-master, security-master]
---
# GDPR data subject requests

A tracked workflow that verifies requesters, finds their data across systems and vendors, and completes access, erasure, correction, portability and objection requests within the legal deadline. This is guidance, not legal advice.

## When to use
- Your product processes personal data of people in the EU or UK.
- Receiving "send me my data" or "delete my account" requests by email or support.
- Building self-service privacy controls.
- Other regimes apply too (for example California, Brazil, India); the same tooling usually serves them with different deadlines and rules.

## Steps
1. Provide intake channels: a web form or in-app option plus a monitored privacy email. Log each request with date received, type and requester.
2. Verify identity proportionately: for logged-in users, re-authentication is enough; avoid collecting more data than needed to verify.
3. Track the deadline: respond without undue delay and within one month of receipt; it can be extended by two further months for complex or numerous requests if you tell the requester within the first month. Other regimes set their own timelines; record the one that applies.
4. Keep a data inventory that maps each personal data field to systems, owners, vendors and retention, so lookups are complete.
5. Build per-system handlers behind one internal API: `export(subjectId)`, `erase(subjectId)`, `rectify(subjectId, fields)`, each returning a status per system.
6. Access (Article 15): provide the data plus purposes, recipients, retention, source and rights information.
7. Portability (Article 20): data the person provided, in a structured, commonly used, machine-readable format such as JSON or CSV.
8. Erasure (Article 17): delete or irreversibly anonymize in primary stores, caches, search indexes and analytics; tell processors to delete; let backups expire on schedule and prevent restored backups from reviving deleted data. Keep data you are legally required to retain (for example invoices) and explain this to the requester.
9. Rectification and objection or restriction: update data, stop processing for the objected purpose, and record flags so jobs respect them.
10. Respond free of charge in most cases, securely (no attachments of sensitive exports over plain email), and keep a record of what was done and when.
11. Review monthly: open requests, deadline risk, systems that failed.

## Checks (done when)
- Every request has a log entry, verification result, deadline and closure date.
- An export for a test user includes data from every system in the inventory.
- Erasure for a test user removes data from all stores and vendors, verified afterwards.
- Restored backups re-apply pending erasures.
- Average response time is within the legal deadline with margin.

## Pitfalls
- Asking for a passport scan from every requester; verification must be proportionate.
- Forgetting vendors, logs, search indexes and data warehouses.
- Deleting data you must retain by law, or keeping data with no basis "just in case".
- Sending exports to an unverified email address.
- Escalate to a data protection officer or privacy counsel for refusals, manifestly unfounded requests, third-party data in exports and cross-border questions.
