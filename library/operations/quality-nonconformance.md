---
name: quality-nonconformance
description: Handles a quality nonconformance from detection to closure: containment, root cause, corrective and preventive action, and verified effectiveness.
category: operations
triggers: [nonconformance, ncr, corrective action, capa, root cause analysis, defect containment, quality issue, 8d report]
agents: [debug-loop, runbook-generator]
---
# Quality Nonconformance and CAPA

Each nonconformance is contained fast, its root cause is proven, corrective and preventive actions are done, and effectiveness is verified with data before closure.

## When to use
- A defect is found in incoming material, production or by a customer.
- The same defect keeps coming back after "fixes".
- An audit asks for evidence of corrective action.
- Setting up a nonconformance process for a quality management system.

## Steps
1. Open an NCR record: id, date, product, lot or batch, quantity affected, where found, description with photos or measurements, requirement not met, reporter.
2. Contain within 24 hours:
   - Quarantine and label suspect stock in all locations, including in transit and at customers if needed.
   - Sort or inspect to separate good from bad.
   - Decide disposition: rework, use as is (with documented approval and, when required, customer concession), return to supplier, scrap.
3. Assess risk: safety or regulatory impact, number of customers affected. Safety-relevant issues escalate immediately to quality leadership.
4. Form a small cross-functional team and define the problem precisely: what, where, when, how many, what is not affected.
5. Find root cause with structured tools: is/is-not analysis, fishbone categories (method, machine, material, people, measurement, environment), 5 whys. Verify the cause by reproducing or switching the defect on and off.
6. Address both why it happened and why it escaped detection.
7. Define corrective actions with owner and due date; prefer error-proofing over retraining alone.
8. Preventive action: apply the fix to similar products, lines and sites; update FMEA, control plans and work instructions.
9. Verify effectiveness over a defined period or volume (for example 3 production runs or 30 days with zero recurrence) before closing.

## Checks (done when)
- Containment covered all suspect stock with recorded quantities.
- Root cause is verified by evidence, not just opinion.
- Each action has owner, due date and completion evidence.
- Documents (work instructions, control plan, FMEA) are updated.
- Effectiveness data shows no recurrence over the defined window.

## Pitfalls
- Closing with "operator retrained" as the only action; it rarely prevents recurrence.
- Root cause equals symptom ("part out of spec"); keep asking why until a process cause appears.
- Forgetting the escape point, so the next defect also reaches the customer.
- Using material "as is" without written approval and traceability.
- Escalate to regulatory or legal specialists when the defect affects safety, regulated products (medical, food, automotive, aviation) or may require a recall or authority notification.
