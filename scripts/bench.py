#!/usr/bin/env python3
"""OFA self-measurement benchmarks. Numbers for README, no competitor comparison.

Usage: python3 scripts/bench.py [--suite route|lint|all] [--out .ofa/bench/<date>.json]

Stdlib only. Runs on the current repo.
"""
import argparse
import json
import statistics
import subprocess
import sys
import time
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

SAMPLE_PROMPTS = [
    "build a landing page for my saas",
    "secure my wordpress site, it was hacked",
    "add stripe checkout to my next.js shop",
    "write the privacy policy for a DPDP-compliant app",
    "design the pricing page for a dev tool",
    "add schema markup to my blog",
    "fix the laggy scroll on mobile",
    "set up CI for a python project",
    "write the ADR for choosing kafka over sqs",
    "run a code review on this diff",
    "pick the right data structure for a dedupe job over 50M rows",
    "make the signup flow accessible",
    "write a release note for v3.2",
    "incident: 500 rate at 3% since 10 minutes ago",
    "audit the UI, feels AI slop",
]


def time_route():
    timings_ms = []
    for prompt in SAMPLE_PROMPTS:
        t0 = time.perf_counter()
        subprocess.run(
            [sys.executable, "-I", "scripts/route.py", prompt, "--json"],
            cwd=ROOT, capture_output=True, text=True, timeout=10,
        )
        timings_ms.append((time.perf_counter() - t0) * 1000)
    return timings_ms


def time_lint():
    t0 = time.perf_counter()
    subprocess.run(
        [sys.executable, "-I", "scripts/lint_text.py", "."],
        cwd=ROOT, capture_output=True, text=True, timeout=60,
    )
    return (time.perf_counter() - t0) * 1000


def repo_sizes():
    total = 0
    files = 0
    agent_count = 0
    command_count = 0
    reference_count = 0
    for p in ROOT.rglob("*"):
        if "__pycache__" in p.parts or ".git" in p.parts or "node_modules" in p.parts:
            continue
        if p.is_file():
            try:
                total += p.stat().st_size
                files += 1
            except OSError:
                pass
    agent_count = len(list((ROOT / "agents").glob("*.md"))) - 1
    command_count = len(list((ROOT / "commands").glob("*.md")))
    reference_count = len(list((ROOT / "references").glob("*.md")))
    return {
        "total_bytes": total,
        "total_files": files,
        "agent_count": agent_count,
        "command_count": command_count,
        "reference_count": reference_count,
    }


def check_suite_pass_rate():
    result = subprocess.run(
        [sys.executable, "scripts/check_suite.py"],
        cwd=ROOT, capture_output=True, text=True, timeout=120,
    )
    last_line = (result.stdout.strip().splitlines() or [""])[-1]
    if "/" in last_line and "checks passed" in last_line:
        try:
            left = last_line.split()[0]
            passed, total = left.split("/")
            return int(passed), int(total)
        except Exception:
            return None, None
    return None, None


def run(suite, out):
    report = {
        "run_date": date.today().isoformat(),
        "repo": str(ROOT),
    }

    if suite in ("all", "route"):
        timings = time_route()
        report["route_ms"] = {
            "samples": len(timings),
            "p50": round(statistics.median(timings), 2),
            "p95": round(statistics.quantiles(timings, n=20)[18], 2) if len(timings) >= 20 else round(max(timings), 2),
            "max": round(max(timings), 2),
            "min": round(min(timings), 2),
        }

    if suite in ("all", "lint"):
        report["lint_ms"] = round(time_lint(), 2)

    if suite in ("all",):
        report["sizes"] = repo_sizes()

    if suite in ("all", "checks"):
        passed, total = check_suite_pass_rate()
        if passed is not None:
            report["check_suite"] = {"passed": passed, "total": total, "pct": round(100 * passed / total, 1)}

    if out:
        out_path = Path(out)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps(report, indent=2), encoding="utf-8")

    print("# OFA benchmarks")
    print()
    print(f"Date: {report['run_date']}")
    print()
    if "route_ms" in report:
        rm = report["route_ms"]
        print(f"- Route: p50 {rm['p50']} ms, p95 {rm['p95']} ms, over {rm['samples']} prompts")
    if "lint_ms" in report:
        print(f"- Lint full tree: {report['lint_ms']} ms")
    if "sizes" in report:
        s = report["sizes"]
        kb = round(s["total_bytes"] / 1024, 1)
        print(f"- Repo size: {kb} KB across {s['total_files']} files; {s['agent_count']} agents, {s['command_count']} commands, {s['reference_count']} references")
    if "check_suite" in report:
        cs = report["check_suite"]
        print(f"- Gate pass rate: {cs['passed']}/{cs['total']} ({cs['pct']}%)")
    print()
    if out:
        print(f"Raw log: {out}")

    return 0


def main():
    parser = argparse.ArgumentParser(description="OFA self-measurement benchmarks.")
    parser.add_argument("--suite", choices=["route", "lint", "checks", "all"], default="all")
    parser.add_argument("--out", help="write raw JSON here", default=".ofa/bench/latest.json")
    args = parser.parse_args()
    return run(args.suite, args.out)


if __name__ == "__main__":
    sys.exit(main())
