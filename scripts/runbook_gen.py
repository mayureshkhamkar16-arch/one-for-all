#!/usr/bin/env python3
"""Runbook generator: read .ofa/alerts.yml + .ofa/owners.yml, write docs/runbooks/<alert>.md

Usage: python3 scripts/runbook_gen.py --alert <name> | --all

Produces a runbook from a template. Missing owners print OWNER MISSING. Stdlib only.
"""
import argparse
import sys
from datetime import date
from pathlib import Path

ROOT = Path.cwd()
ALERTS = ROOT / ".ofa" / "alerts.yml"
OWNERS = ROOT / ".ofa" / "owners.yml"
OUT_DIR = ROOT / "docs" / "runbooks"

TEMPLATE = """# Runbook: {name}

_generated: {today} (regenerate with `python3 scripts/runbook_gen.py --alert {name}`)_

## What this alert means
{description}

## Immediate check (first 60 seconds)
1. Open the dashboard: {dashboard}
2. Run: `{check_cmd}`
3. Expect: {check_expected}

## Likely causes (ranked)
{causes}

## Mitigation
{steps}

## Rollback
```
{rollback}
```

## Escalation
- Primary owner: {owner}
- Backup: {backup}
- If no reply in 15 minutes: {fallback}

## Related
- Dashboards: {dashboard}
- Prior incidents: see `.ofa/incidents/` (post-mortems)

## Next step
- After mitigation, open a postmortem doc with `/ofa-doc postmortem <incident>`.
"""


def parse_yamlish(path):
    if not path.exists():
        return {}
    out = {}
    current = None
    for line in path.read_text(encoding="utf-8").splitlines():
        raw = line.rstrip()
        stripped = raw.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if raw.startswith("  ") and current and ":" in stripped:
            key, val = stripped.split(":", 1)
            out[current][key.strip()] = val.strip()
        elif stripped.endswith(":"):
            current = stripped[:-1]
            out[current] = {}
        elif ":" in stripped:
            key, val = stripped.split(":", 1)
            out[key.strip()] = val.strip()
    return out


def gen_one(name, alerts, owners):
    alert = alerts.get(name, {})
    owner_name = alert.get("owner") or "OWNER MISSING"
    owner_info = owners.get(owner_name, {})
    owner_contact = owner_info.get("contact", "contact not set")
    backup = alert.get("backup") or "BACKUP MISSING"
    fallback = alert.get("fallback") or "FALLBACK MISSING - define in .ofa/alerts.yml"
    causes = alert.get("causes", "- cause 1\n- cause 2\n- cause 3")
    steps = alert.get("steps", "1. step 1\n2. step 2\n3. step 3")
    if isinstance(causes, str) and "," in causes:
        causes = "\n".join(f"- {c.strip()}" for c in causes.split(","))

    out = TEMPLATE.format(
        name=name,
        today=date.today().isoformat(),
        description=alert.get("description", "DESCRIPTION MISSING"),
        dashboard=alert.get("dashboard", "DASHBOARD URL MISSING"),
        check_cmd=alert.get("check_cmd", "echo 'check command missing'"),
        check_expected=alert.get("check_expected", "expected value missing"),
        causes=causes,
        steps=steps,
        rollback=alert.get("rollback", "rollback command missing"),
        owner=f"{owner_name}  ({owner_contact})",
        backup=backup,
        fallback=fallback,
    )
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUT_DIR / f"{name}.md").write_text(out, encoding="utf-8")
    missing = [w for w in ("OWNER MISSING", "BACKUP MISSING", "FALLBACK MISSING", "DESCRIPTION MISSING", "DASHBOARD URL MISSING") if w in out]
    return name, missing


def main():
    parser = argparse.ArgumentParser(description="Generate on-call runbooks from alerts + owners.")
    g = parser.add_mutually_exclusive_group(required=True)
    g.add_argument("--alert")
    g.add_argument("--all", action="store_true")
    args = parser.parse_args()

    alerts = parse_yamlish(ALERTS)
    owners = parse_yamlish(OWNERS)
    if args.all:
        if not alerts:
            print(f"no alerts in {ALERTS}", file=sys.stderr)
            return 2
        for name in alerts:
            n, missing = gen_one(name, alerts, owners)
            print(f"wrote docs/runbooks/{n}.md" + (f" (TODOs: {missing})" if missing else ""))
    else:
        n, missing = gen_one(args.alert, alerts, owners)
        print(f"wrote docs/runbooks/{n}.md" + (f" (TODOs: {missing})" if missing else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
