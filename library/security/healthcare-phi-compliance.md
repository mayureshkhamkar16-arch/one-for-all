---
name: healthcare-phi-compliance
description: Maps and protects health data in software across major privacy regimes, covering minimization, access, de-identification, vendors and breach duties.
category: security
triggers: [phi, health data privacy, healthcare compliance, medical data security, patient data, de-identification, special category data, health app privacy]
agents: [legal-compliance, security-master, backend-data-master]
---
# Health data protection in software

A product that knows where every piece of health data lives, collects only what it needs, limits and logs access, and is ready for breach and vendor obligations in each market it serves. This is engineering guidance, not legal advice.

## When to use
- Building telehealth, patient portals, clinical tools, wellness or fitness apps that store health information.
- Selling to hospitals, clinics, insurers or pharma.
- Expanding to a new country with health data rules.
- Adding analytics, AI or third-party services that might see health data.

## Steps
1. Identify applicable rules per market with counsel: for example HIPAA in the United States, GDPR special category data (Article 9) in the EU and UK, and national health data or data protection laws elsewhere. Record which apply and why.
2. Map the data: every field that is health data or could identify a patient, where it is collected, stored, processed, logged, backed up and sent. Include analytics, crash reports and support tools.
3. Minimize: drop fields you do not need, shorten retention, and keep health data out of URLs, push notification text, logs and error trackers.
4. Lawful basis and consent: document the basis per purpose; where explicit consent is required, capture it granularly with a timestamp and version.
5. Access control: role-based access with least privilege, MFA for all staff, break-glass access that is logged and reviewed.
6. Encrypt in transit (TLS 1.2 or higher) and at rest, with managed keys and rotation; separate identifiers from clinical data where practical.
7. De-identify for analytics and AI: remove direct identifiers, assess re-identification risk, and prefer aggregate data. Under HIPAA use Safe Harbor or Expert Determination; elsewhere follow local anonymization guidance.
8. Vendors: sign the required agreements (for example a business associate agreement or a data processing agreement) before any vendor sees health data; check data residency and transfer rules.
9. Audit logging: who viewed or changed which record and when, kept tamper-evident and reviewed.
10. Breach readiness: a runbook with assessment steps and notification deadlines per regime (for example GDPR requires notifying the supervisory authority within 72 hours where required; HIPAA sets its own timelines).

## Checks (done when)
- A data map lists every health data field, location and vendor.
- No health data appears in logs, analytics events, URLs or notification previews (sampled and verified).
- Every vendor touching health data has a signed agreement on file.
- Access to patient records is role-limited, MFA-protected and audit-logged.
- A breach runbook with per-regime deadlines exists and was rehearsed.

## Pitfalls
- Sending health data to analytics or ad pixels by accident through page URLs or event names.
- Assuming "wellness" apps are outside all health data rules; several regimes still apply.
- Calling data anonymous when it is only pseudonymized.
- Signing with vendors after integration instead of before.
- Escalate to a qualified privacy lawyer or compliance officer for applicability, cross-border transfers, consent design and any suspected breach.
