#!/usr/bin/env python3
"""Post-ship watchdog: threshold-based nudges on signals in .ofa/watchdog.yml.

Usage: python3 scripts/watchdog.py [--config .ofa/watchdog.yml]

Minimal, config-driven. Reads a plain YAML-ish (key: value) config of named signals and thresholds; reads current values from the user-provided fetch script output or from .ofa/watchdog/signals.json.
Never auto-fixes; prints nudges and writes .ofa/watchdog/<date>-report.md.
Stdlib only.
"""
import argparse
import json
import sys
from datetime import date
from pathlib import Path

ROOT = Path.cwd()
DEF_CFG = ROOT / ".ofa" / "watchdog.yml"
STATE = ROOT / ".ofa" / "watchdog"


def parse_cfg(path):
    cfg = {"signals": {}, "baseline": {}}
    if not path.exists():
        print(f"WARN: no config at {path}; create one with keys like `error_rate: 2.0` (relative to baseline)", file=sys.stderr)
        return cfg
    current = cfg["signals"]
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if line.endswith(":"):
            section = line.rstrip(":")
            if section in cfg:
                current = cfg[section]
            continue
        if ":" in line:
            key, val = line.split(":", 1)
            try:
                current[key.strip()] = float(val.strip())
            except ValueError:
                current[key.strip()] = val.strip()
    return cfg


def read_signals():
    sig = STATE / "signals.json"
    if not sig.exists():
        return {}
    try:
        return json.loads(sig.read_text(encoding="utf-8"))
    except Exception:
        return {}


def classify(name, current, threshold, baseline):
    if baseline == 0:
        return "no-baseline"
    ratio = current / baseline
    if ratio >= threshold:
        if ratio >= threshold * 1.5:
            return "S1"
        return "S2"
    if ratio >= threshold * 0.8:
        return "S3"
    return "ok"


def run(cfg_path):
    STATE.mkdir(parents=True, exist_ok=True)
    cfg = parse_cfg(cfg_path)
    signals = read_signals()
    lines = [f"# Watchdog  --  {date.today().isoformat()}", ""]
    s1_count = 0
    for name, threshold in cfg.get("signals", {}).items():
        current = signals.get(name)
        baseline = cfg.get("baseline", {}).get(name, 0)
        if current is None:
            lines.append(f"- {name}: no reading in .ofa/watchdog/signals.json (feed it from your fetch script)")
            continue
        cls = classify(name, current, threshold, baseline)
        if cls == "S1":
            s1_count += 1
        lines.append(f"- {name}: current {current} / baseline {baseline} / threshold x{threshold} -> {cls}")
    out = STATE / f"{date.today().isoformat()}-report.md"
    out.write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines))
    print(f"\nwrote {out}")
    return 1 if s1_count else 0


def main():
    parser = argparse.ArgumentParser(description="Threshold-based post-ship watchdog.")
    parser.add_argument("--config", default=str(DEF_CFG))
    args = parser.parse_args()
    return run(Path(args.config))


if __name__ == "__main__":
    sys.exit(main())
