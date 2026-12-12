---
name: network-ssh-automation
description: Automates network device changes over SSH with Netmiko, NAPALM or Ansible, using dry runs, batches and rollback; use when scaling past manual CLI.
category: devops
triggers: [network automation, netmiko, napalm, ansible network, ssh automation, bulk config push, config backup script, show command collection]
agents: [devops-master, tdd-loop, security-master]
---
# Network Automation over SSH

Repeatable, reviewed scripts collect state and push changes to many devices safely, with diffs before apply, small batches and a tested rollback.

## When to use
- The same change must go to tens or hundreds of devices.
- Nightly config backups or inventory collection are done by hand.
- Pre and post change checks need to be consistent across engineers.

## Steps
1. Source of truth: keep inventory (hostname, management IP, platform, site, role) in a file or system such as NetBox; never hardcode device lists in scripts.
2. Credentials from env or a vault, never in code or inventory files committed to git. Use a dedicated automation account with the least privilege the task needs, and SSH keys where devices support them.
3. Start read-only: collect `show` output first. Netmiko example:
```python
import os
from netmiko import ConnectHandler

device = {
    "device_type": "cisco_ios",
    "host": "10.20.99.11",
    "username": os.environ["NET_USER"],
    "password": os.environ["NET_PASS"],
}
with ConnectHandler(**device) as conn:
    print(conn.send_command("show ip interface brief"))
```
4. Parse structured data instead of regex where possible (TextFSM or Genie parsers via `use_textfsm=True` in Netmiko, or NAPALM getters such as `get_facts` and `get_interfaces`).
5. For changes, prefer tools that diff before commit: NAPALM `load_merge_candidate` or `load_replace_candidate`, then `compare_config`, then `commit_config` or `discard_config`. With Ansible, use `--check --diff` against network modules that support check mode.
6. Render configs from templates (Jinja2) plus variables per device; review the rendered output in a pull request.
7. Roll out in waves: one lab or canary device, then a small batch, then the rest; stop automatically on the first failure. Limit concurrency to avoid overloading AAA servers.
8. Run pre and post checks per device (interfaces up, neighbor counts, routes, reachability) and compare; fail the wave if they differ unexpectedly.
9. Save configs after success and back up before and after each device change.
10. Log every session (device, user, commands, result) to an audit log; redact secrets.
11. Set timeouts and handle prompts, slow devices and connection failures explicitly; report a per-device summary.

## Checks (done when)
- A dry run produces a per-device diff that is reviewed before apply.
- The canary device change passes post-checks before batches continue.
- A forced failure on one device stops the rollout and leaves other devices untouched.
- Credentials are not present in the repository or logs.
- Nightly backup job stores configs with timestamps and alerts on failures.

## Pitfalls
- Pushing to all devices in parallel with no canary turns one typo into a network-wide outage.
- Screen-scraping with fragile regex breaks on version changes; use parsers or APIs (NETCONF, RESTCONF, gNMI) where available.
- Ignoring command errors returned as text (for example "% Invalid input"); check output for error markers.
- Running automation with a personal admin account makes audits and revocation hard.
- Forgetting to save config: changes vanish on the next reload.
