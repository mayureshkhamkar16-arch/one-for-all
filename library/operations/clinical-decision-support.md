---
name: clinical-decision-support
description: Designs clinical decision support features with clear intended use, evidence-based rules, clinician override, alert fatigue controls and safety review.
category: operations
triggers: [clinical decision support, cds alert, drug interaction alert, clinical rules, care gap reminder, sepsis alert, cds hooks, medical alert fatigue]
agents: [ai-engineering-master, security-master, qa-jury]
---
# Clinical Decision Support

A decision support feature has a written intended use, traceable evidence for every rule, alerts clinicians trust and can override, and a safety review before and after go-live. This is guidance for building tools; it is not medical advice and does not replace clinical judgment.

## When to use
- Adding alerts, reminders or risk scores to a clinical workflow.
- Clinicians ignore most existing alerts.
- Turning a clinical guideline into software rules.
- Deciding whether a feature may count as regulated medical device software.

## Steps
1. Write the intended use: user (physician, nurse, pharmacist), patient population, clinical setting, the decision supported, and whether the output informs or drives the decision.
2. Check regulatory status early. In many regions software that analyzes patient data to diagnose or recommend treatment can be a regulated medical device; get a regulatory assessment before building.
3. For each rule, record the source guideline or study, version, date, the logic in plain language, the inputs (with codes such as LOINC or SNOMED CT) and the clinical owner who approved it.
4. Show the reasoning with every suggestion: which data triggered it, the source, and the recommended action, so clinicians can verify rather than trust a black box.
5. Fit the workflow: deliver at the moment of decision (for example on order entry via a hook into the EHR), to the right role, with one-click actions.
6. Control alert fatigue:
   - Tier by severity; only critical items interrupt.
   - Suppress duplicates and alerts already acted on.
   - Require an override reason only for high-severity alerts.
7. Handle missing or stale data explicitly: say "insufficient data" rather than silently not firing or firing on old values.
8. Validate on retrospective, de-identified data: sensitivity, positive predictive value, alerts per clinician per shift. Review a sample of fired and missed cases with clinicians.
9. After go-live, monitor override rates, alert volume, outcomes the rule targets, and incident reports; review rules on a set schedule and when guidelines change.

## Checks (done when)
- Intended use and regulatory assessment are documented and signed by a clinical owner.
- Every rule links to its evidence source and version.
- Retrospective validation reports sensitivity, PPV and alert burden.
- Clinicians can see why an alert fired and override it.
- A monitoring dashboard and rule review schedule exist.

## Pitfalls
- Firing interruptive alerts for low-value items, training clinicians to click through critical ones.
- Hard-stopping care without a documented override path for emergencies.
- Rules built on local codes that break when the code set changes.
- Validating only on cases where the condition was present, ignoring false positive load.
- Escalate to clinical safety officers, regulatory specialists and legal counsel when: the tool recommends diagnosis or dosing, uses machine learning, targets high-risk conditions, or is deployed across countries.
