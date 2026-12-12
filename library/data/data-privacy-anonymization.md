---
name: data-privacy-anonymization
description: Reduces privacy risk in datasets with data minimization, pseudonymization, anonymization techniques and re-identification testing before sharing or analysis.
category: data
triggers: [anonymize data, pseudonymization, pii, personal data, de-identification, data masking, k-anonymity, gdpr data]
agents: [legal-compliance, security-master, backend-data-master]
---
# Data privacy: minimize, pseudonymize, anonymize

Datasets used for analytics, testing or sharing carry only the personal data needed, with identifiers protected and re-identification risk assessed and documented.

## When to use
- Copying production data to staging, test or analytics environments.
- Sharing data with partners, vendors, researchers or an LLM provider.
- Logging or analytics pipelines that capture personal data.
- Preparing data for publication or open datasets.

## Steps
1. Inventory: list every field and classify it as direct identifier (name, email, phone, national id), quasi-identifier (birth date, postcode, gender, job title, rare events), sensitive (health, biometrics, religion, precise location, financial), or non-personal.
2. Minimize first: drop fields not needed for the purpose; aggregate where row-level data is not required. Record the purpose for each kept field.
3. Pseudonymize direct identifiers: replace with keyed hashes (HMAC with a secret key stored in a secret manager, `<PSEUDONYM_KEY>`) or random tokens with a separate mapping table under restricted access. Plain unsalted hashes of emails or phone numbers can be reversed by brute force.
4. Generalize quasi-identifiers: birth date to year or age band, postcode to a broader area, timestamps to day or week, rare categories grouped into "other".
5. Measure re-identification risk: check k-anonymity (every combination of quasi-identifiers appears at least k times, for example k of 5 to 10 or higher for public release), look for unique records, and consider attribute disclosure (l-diversity) for sensitive fields.
6. For aggregate statistics released widely, consider differential privacy (adding calibrated noise) using a maintained library rather than custom code.
7. Free text and images: run PII detection (named entity recognition plus regex for emails, phone numbers, ids) and review samples by hand; detection is never perfect.
8. Test data: prefer synthetic data generated to match schemas and distributions; if using masked production data, keep it under the same access controls as production.
9. Legal view: in many jurisdictions pseudonymized data is still personal data; only properly anonymized data falls outside privacy law, and the bar is high. Document the assessment and escalate to a privacy or legal professional for sharing, publication, cross-border transfers or sensitive categories.
10. Document the transformation pipeline, keep it in code, and re-run the risk checks whenever fields or joins change.

## Checks (done when)
- Field inventory with classification and purpose exists.
- Direct identifiers are removed or pseudonymized with a keyed method; keys are not in the dataset or repo.
- k-anonymity or uniqueness check results are recorded for quasi-identifiers.
- A manual review of free text samples found no remaining identifiers.
- The legal or privacy review outcome is recorded before sharing.

## Pitfalls
- Removing names but keeping birth date, postcode and gender together, which can identify many people.
- Unsalted hashing of emails or phone numbers, which is reversible.
- Joining "anonymous" datasets that together re-identify people.
- Forgetting identifiers in logs, URLs, file names and free text comments.
- Treating masked test data as low risk and giving it broad access.
