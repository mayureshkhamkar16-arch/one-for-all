---
name: healthcare-emr-integration
description: Integrates an application with electronic medical record systems via HL7 FHIR and SMART on FHIR or HL7 v2, with patient matching, consent and audit controls.
category: operations
triggers: [emr integration, ehr integration, fhir api, smart on fhir, hl7 v2, patient data sync, clinical data integration, fhir resources]
agents: [integrations, security-master, api-contract]
---
# Healthcare EMR Integration

The app reads and writes the minimum clinical data it needs through standard interfaces, patients are matched safely, and every access is authorized and audited. This is technical guidance; regulatory obligations need specialist review.

## When to use
- Building an app that launches from or syncs with an EHR or EMR.
- Receiving admission, discharge or lab feeds from a hospital system.
- Choosing between FHIR APIs and HL7 v2 interfaces.
- Preparing for a security or privacy review of clinical data flows.

## Steps
1. Define the data contract: which resources (for example `Patient`, `Encounter`, `Observation`, `Condition`, `MedicationRequest`), read or write, frequency, and why each is needed. Minimum necessary data only.
2. Pick the interface the site supports:
   - FHIR R4 REST for modern APIs, with SMART on FHIR (OAuth 2.0) for user or patient launch.
   - SMART Backend Services for system-to-system access.
   - HL7 v2 messages (for example ADT for admissions, ORU for results) over the site's interface engine for legacy feeds.
3. Request narrow scopes, for example `patient/Observation.read` (SMART v1) or `patient/Observation.rs` (SMART v2), not broad `*` scopes.
4. Query with search parameters, and follow paging links:

```http
GET [base]/Observation?patient=<id>&category=vital-signs&date=ge2026-01-01
Authorization: Bearer <ACCESS_TOKEN>
```

5. Patient matching: match on multiple identifiers (MRN with its assigning system, name, birth date). Never auto-merge on name and birth date alone; send uncertain matches to human review.
6. Map codes to standard terminologies (LOINC for observations, SNOMED CT for clinical findings, RxNorm or local drug codes) and keep source codes alongside.
7. Handle consent and restrictions: respect sensitive-data flags and patient consent records provided by the source.
8. Security: TLS everywhere, encrypt at rest, short-lived tokens, secrets from a vault, role-based access, and an immutable audit log of who accessed which patient and when.
9. Test against a vendor sandbox with synthetic patients only; never use real patient data in development.

## Checks (done when)
- Each requested scope maps to a documented need.
- Integration tests pass against the sandbox for every resource read and write.
- Ambiguous patient matches go to a review queue, verified with test cases.
- Audit log records user, patient, resource, action and time for every access.
- No real patient data exists in non-production environments.

## Pitfalls
- Requesting wide scopes "for later", which fails reviews and increases breach impact.
- Ignoring paging and returning partial patient histories.
- Dropping source codes during mapping, losing clinical meaning.
- Logging full payloads with patient data in application logs.
- Escalate to privacy, legal and clinical safety specialists when: handling data across borders, writing data back into the record, using data for analytics or AI training, or when health data laws in your markets (which differ widely) may apply.
