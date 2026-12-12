---
name: network-config-validation
description: Validates network configs against policy and intent with compliance rules and model-based analysis; use to catch errors before a change ships.
category: devops
triggers: [network config validation, config compliance, batfish, golden config, pre change check, acl analysis, config drift, network linting]
agents: [devops-master, qa-jury, security-master]
---
# Network Configuration Validation

Every network change is checked against a golden baseline and the intended behavior before it reaches devices, and drift from that baseline is detected continuously.

## When to use
- Reviewing ACL, routing or VLAN changes before a maintenance window.
- Auditing many devices against a security baseline.
- Setting up network CI so config changes go through pull requests.

## Steps
1. Store configs in git: nightly backups for actual state, and templates plus variables for intended state.
2. Define the golden baseline as rules, for example: SSH v2 only, no telnet, NTP servers set, syslog host set, SNMPv3 only, AAA configured, banner present, unused ports shut, BPDU guard on access ports.
3. Write compliance checks as code: regex or parsed-config checks in Python (ciscoconfparse2 or similar), or a compliance feature of your network automation platform. Each rule has an ID, severity and remediation text.
4. Model-based validation with Batfish: load the candidate configs as a snapshot and ask questions, for example undefined references, unused structures, BGP session compatibility, and whether a flow is permitted:
```python
from pybatfish.client.session import Session
from pybatfish.datamodel.flow import HeaderConstraints

bf = Session(host="localhost")
bf.init_snapshot("snapshots/candidate", name="candidate", overwrite=True)
print(bf.q.undefinedReferences().answer().frame())
print(bf.q.bgpSessionCompatibility().answer().frame())
print(bf.q.reachability(headers=HeaderConstraints(dstIps="10.20.20.10", applications=["ssh"])).answer().frame())
```
5. Compare candidate to current: differential questions (reachability or ACL behavior before vs after) reveal unintended side effects of an ACL edit.
6. Test intent with explicit cases: list must-allow and must-deny flows (source, destination, port) and assert each in CI.
7. Run all checks in CI on every pull request; block merge on high-severity failures.
8. Drift detection: compare nightly backups to the rendered intended config and alert on unexplained differences.
9. Post-change validation on devices: operational checks (interfaces, neighbors, routes, test flows) compared to pre-change snapshots.
10. Track exceptions with an owner and expiry instead of silently disabling rules.

## Checks (done when)
- Every device config passes the baseline rules or has a documented, time-limited exception.
- CI runs validation on each config pull request and blocks on failures.
- Must-allow and must-deny flow tests all pass for the candidate snapshot.
- Drift reports run nightly and unexplained drift is zero or ticketed.

## Pitfalls
- Text-only checks miss behavior: an ACL line can exist but be shadowed by an earlier line; use model-based analysis for reachability.
- Validating templates but not the rendered per-device output misses variable mistakes.
- Golden configs that ignore platform differences produce false alarms and get ignored.
- Skipping post-change checks because pre-change validation passed; real devices still differ from models.
- Letting exceptions pile up without expiry hides real risk.
