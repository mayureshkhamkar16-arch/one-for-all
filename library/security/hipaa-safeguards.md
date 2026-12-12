---
name: hipaa-safeguards
description: Implements the US HIPAA Security Rule administrative, physical and technical safeguards for systems that create, store or transmit ePHI.
category: security
triggers: [hipaa, hipaa security rule, ephi, hipaa compliance checklist, business associate agreement, hipaa risk analysis, hipaa technical safeguards, hipaa audit logs]
agents: [legal-compliance, security-master, devops-master]
---
# HIPAA Security Rule safeguards

A system and team with documented, working safeguards for electronic protected health information under the US HIPAA Security Rule. HIPAA applies to US covered entities and their business associates; other countries have their own rules. This is guidance, not legal advice.

## When to use
- You are a US covered entity (provider, health plan, clearinghouse) or a business associate serving one.
- A US healthcare customer asks you to sign a business associate agreement.
- Preparing for a customer security review or a compliance audit.
- Moving ePHI workloads to a new cloud or vendor.

## Steps
1. Confirm status with counsel: covered entity, business associate, or neither. Identify every system that creates, receives, maintains or transmits ePHI.
2. Administrative safeguards (45 CFR 164.308):
   - Run and document a risk analysis covering threats, vulnerabilities, likelihood and impact for each ePHI system, and a risk management plan.
   - Name a security official.
   - Workforce: role-based access approval, onboarding and offboarding steps, security awareness training, a sanctions policy.
   - Incident procedures, contingency plan (backups, disaster recovery, emergency mode), and periodic evaluation.
   - Business associate agreements with every vendor handling ePHI, signed before access.
3. Physical safeguards (164.310): facility access controls (usually inherited from your cloud provider, documented), workstation and device policies, media disposal and re-use rules, full-disk encryption on laptops.
4. Technical safeguards (164.312):
   - Access control: unique user IDs, emergency access procedure, automatic logoff, encryption of ePHI.
   - Audit controls: record access and changes to ePHI, retain logs, and review them on a schedule.
   - Integrity: protect ePHI from improper change (checksums, versioning, restricted write paths).
   - Person or entity authentication: MFA for workforce access.
   - Transmission security: TLS for all ePHI in transit, no ePHI in email unless encrypted.
5. Cloud: use only services covered by your provider's BAA, and configure them per the provider's guidance (encryption, logging, private networking).
6. Keep policies and evidence: documentation must be retained for six years from creation or last effective date.
7. Prepare breach response: assessment of compromise probability, notification to individuals without unreasonable delay and no later than 60 days after discovery, plus regulator and media notices where thresholds apply.
8. Review yearly and after major changes; update the risk analysis.

## Checks (done when)
- A dated risk analysis and risk management plan exist and cover every ePHI system.
- Every vendor with ePHI access has a signed BAA.
- Unique IDs, MFA, automatic logoff and audit logging are verified on each ePHI system.
- ePHI is encrypted at rest and in transit, including backups.
- Training records, policies and evidence are retained and current.

## Pitfalls
- Treating a cloud provider's BAA as full compliance; you still own configuration and access.
- Using a service not covered by the BAA (for example an analytics or AI tool) for ePHI.
- Collecting audit logs nobody reviews.
- A one-time risk analysis that is never updated.
- Escalate to a qualified HIPAA attorney or compliance officer for status questions, BAA terms and any suspected breach.
