#!/usr/bin/env python3
"""Council: multi-model consensus with optional auto-calling of API providers.

Auto-call picks up credentials from env vars:
  ANTHROPIC_API_KEY, OPENAI_API_KEY, GEMINI_API_KEY (or GOOGLE_API_KEY), OPENROUTER_API_KEY.

Missing keys -> that seat stays empty and the tally proceeds with whoever answered.

Standard library only (urllib). No pip install.

Commands:
  build "<question>"                  # scaffold the round folder
  auto  [--timeout 60]                # call every provider whose key is set, fill slots
  tally --mode majority|weighted|compose
  seats                               # print the seat map

Example (fully automated):
  export ANTHROPIC_API_KEY=... OPENAI_API_KEY=... GEMINI_API_KEY=...
  python3 scripts/council.py build "Edge or Lambda for the webhook receiver?"
  python3 scripts/council.py auto
  python3 scripts/council.py tally --mode weighted
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from collections import Counter
from pathlib import Path

ROOT = Path(os.environ.get("OFA_WORK_DIR", ".ofa"))
COUNCIL = ROOT / "council"
HERE = Path(__file__).resolve().parent

# seat_name -> (class, provider, default_model_id)
SEATS = [
    ("xl-anthropic", "XL", "anthropic", "claude-opus-5-5"),
    ("xl-openai", "XL", "openai", "gpt-6-astra"),
    ("xl-google", "XL", "google", "gemini-pro-latest"),
    ("l-anthropic", "L", "anthropic", "claude-sonnet-5-5"),
    ("l-openai", "L", "openai", "gpt-6.2-sol"),
]

DEFAULT_TIMEOUT = 60
HTTPS_PROXY_CA = "/root/.ccr/ca-bundle.crt"  # only applied if present


def _round() -> int:
    if not COUNCIL.exists():
        return 1
    rounds = [int(p.name.split("-")[1]) for p in COUNCIL.glob("round-*") if p.name.startswith("round-")]
    return (max(rounds) + 1) if rounds else 1


def _latest_round() -> Path | None:
    if not COUNCIL.exists():
        return None
    rounds = sorted(COUNCIL.glob("round-*"))
    return rounds[-1] if rounds else None


def _build(question: str) -> int:
    r = _round()
    rd = COUNCIL / f"round-{r:02d}"
    rd.mkdir(parents=True, exist_ok=True)
    (rd / "QUESTION.md").write_text(
        f"# Question (round {r})\n\n{question}\n\nAsked: {dt.datetime.now().isoformat(timespec='seconds')}\n"
    , encoding="utf-8")
    for seat, cls, _p, _m in SEATS:
        slot = rd / f"{seat}.md"
        if not slot.exists():
            slot.write_text(f"<!-- answer for {seat}; run `council auto` or paste manually -->\n", encoding="utf-8")
    print(f"[OFA] council round {r} at {rd}")
    print("Run: python3 scripts/council.py auto")
    print("Or paste answers manually, then: python3 scripts/council.py tally --mode weighted")
    return 0


# ---- providers --------------------------------------------------------------


def _http(url: str, data: bytes, headers: dict, timeout: int) -> dict:
    req = urllib.request.Request(url, data=data, headers=headers, method="POST")
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8"))


def _anthropic(q: str, model: str, timeout: int) -> str:
    key = os.environ.get("ANTHROPIC_API_KEY")
    if not key:
        raise RuntimeError("ANTHROPIC_API_KEY not set")
    body = json.dumps({
        "model": model,
        "max_tokens": 1024,
        "messages": [{"role": "user", "content": q}],
    }).encode("utf-8")
    headers = {
        "x-api-key": key,
        "anthropic-version": "2023-06-01",
        "content-type": "application/json",
    }
    r = _http("https://api.anthropic.com/v1/messages", body, headers, timeout)
    parts = r.get("content") or []
    return "".join(p.get("text", "") for p in parts if p.get("type") == "text").strip()


def _openai(q: str, model: str, timeout: int) -> str:
    key = os.environ.get("OPENAI_API_KEY")
    if not key:
        raise RuntimeError("OPENAI_API_KEY not set")
    body = json.dumps({
        "model": model,
        "messages": [{"role": "user", "content": q}],
    }).encode("utf-8")
    headers = {"authorization": f"Bearer {key}", "content-type": "application/json"}
    r = _http("https://api.openai.com/v1/chat/completions", body, headers, timeout)
    return r["choices"][0]["message"]["content"].strip()


def _google(q: str, model: str, timeout: int) -> str:
    key = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
    if not key:
        raise RuntimeError("GEMINI_API_KEY not set")
    body = json.dumps({"contents": [{"parts": [{"text": q}]}]}).encode("utf-8")
    headers = {"content-type": "application/json"}
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={key}"
    r = _http(url, body, headers, timeout)
    parts = r["candidates"][0]["content"]["parts"]
    return "".join(p.get("text", "") for p in parts).strip()


PROVIDERS = {"anthropic": _anthropic, "openai": _openai, "google": _google}


def _auto(timeout: int) -> int:
    rd = _latest_round()
    if rd is None:
        print("no council round; run `build` first", file=sys.stderr)
        return 1
    question = (rd / "QUESTION.md").read_text(encoding="utf-8")
    # drop the heading, keep the body
    body = re.sub(r"^#\s+.*\n+", "", question).strip()
    filled = 0
    skipped = 0
    for seat, cls, provider, model in SEATS:
        slot = rd / f"{seat}.md"
        current = slot.read_text(encoding="utf-8").strip()
        if current and not current.startswith("<!--"):
            continue
        env_override = os.environ.get(f"OFA_MODEL_{cls}")
        chosen = env_override if env_override else model
        try:
            t0 = time.time()
            answer = PROVIDERS[provider](body, chosen, timeout)
            t1 = time.time()
            slot.write_text(f"<!-- model={chosen} dur={t1-t0:.1f}s -->\n{answer}\n", encoding="utf-8")
            print(f"[OFA] {seat} ({chosen}): {t1-t0:.1f}s, {len(answer)} chars")
            filled += 1
        except (urllib.error.HTTPError, urllib.error.URLError, RuntimeError, KeyError, TimeoutError) as e:
            slot.write_text(f"<!-- skipped: {type(e).__name__}: {e} -->\n", encoding="utf-8")
            print(f"[OFA] {seat}: skipped ({type(e).__name__})")
            skipped += 1
    print(f"[OFA] auto done: filled={filled} skipped={skipped}")
    print("Next: python3 scripts/council.py tally --mode weighted")
    return 0 if filled > 0 else 1


# ---- tally -----------------------------------------------------------------


def _read_seats(rd: Path) -> list[tuple[str, str, str]]:
    seats: list[tuple[str, str, str]] = []
    for seat, cls, _p, _m in SEATS:
        slot = rd / f"{seat}.md"
        if not slot.exists():
            continue
        text = slot.read_text(encoding="utf-8")
        text = re.sub(r"<!--.*?-->", "", text, flags=re.DOTALL).strip()
        if not text:
            continue
        seats.append((seat, cls, text))
    return seats


def _vote_key(answer: str) -> str:
    for line in answer.splitlines():
        line = line.strip().lower()
        if line:
            return line[:120]
    return ""


def _tally(mode: str) -> int:
    rd = _latest_round()
    if rd is None:
        print("no rounds yet", file=sys.stderr)
        return 1
    seats = _read_seats(rd)
    if not seats:
        print("no answers yet; run `auto` or paste manually", file=sys.stderr)
        return 1
    if mode == "majority":
        counter = Counter(_vote_key(a) for _s, _c, a in seats)
        top, votes = counter.most_common(1)[0]
        verdict = "majority" if votes > len(seats) / 2 else "plurality"
        (rd / "VERDICT.md").write_text(
            f"# Verdict ({verdict})\n\nTop first line: {top}\nVotes: {votes} / {len(seats)}\n\n"
        , encoding="utf-8")
        print(f"[OFA] verdict: {verdict}  {votes}/{len(seats)}")
        return 0
    if mode == "weighted":
        weights = {"XL": 3, "L": 2, "M": 1, "S": 1}
        by: Counter[str] = Counter()
        for _s, c, a in seats:
            by[_vote_key(a)] += weights.get(c, 1)
        top, w = by.most_common(1)[0]
        (rd / "VERDICT.md").write_text(f"# Verdict (weighted)\n\nTop: {top}\nWeight: {w}\n\n", encoding="utf-8")
        print(f"[OFA] weighted verdict: {top}  weight={w}")
        return 0
    if mode == "compose":
        out = ["# Composed verdict\n", "## Distinct positions\n"]
        seen: set[str] = set()
        for _s, _c, a in seats:
            k = _vote_key(a)
            if k and k not in seen:
                seen.add(k)
                out.append(f"- {k}")
        out.append("\n## Full answers\n")
        for s, c, a in seats:
            out.append(f"### {s} ({c})\n\n{a}\n")
        (rd / "VERDICT.md").write_text("\n".join(out), encoding="utf-8")
        print(f"[OFA] composed verdict at {rd / 'VERDICT.md'}")
        return 0
    print(f"unknown mode: {mode}", file=sys.stderr)
    return 2


def _seats_cmd() -> int:
    print(f"{'seat':<16} {'class':<4} {'provider':<10} {'default model'}")
    for seat, cls, prov, model in SEATS:
        override = os.environ.get(f"OFA_MODEL_{cls}")
        has_key = {
            "anthropic": bool(os.environ.get("ANTHROPIC_API_KEY")),
            "openai": bool(os.environ.get("OPENAI_API_KEY")),
            "google": bool(os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")),
        }.get(prov, False)
        print(f"{seat:<16} {cls:<4} {prov:<10} {override or model}{'  [key]' if has_key else '  [no key]'}")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    sp = ap.add_subparsers(dest="cmd", required=True)
    b = sp.add_parser("build")
    b.add_argument("question")
    a = sp.add_parser("auto")
    a.add_argument("--timeout", type=int, default=DEFAULT_TIMEOUT)
    t = sp.add_parser("tally")
    t.add_argument("--mode", choices=["majority", "weighted", "compose"], default="weighted")
    sp.add_parser("seats")
    args = ap.parse_args()
    if args.cmd == "build":
        return _build(args.question)
    if args.cmd == "auto":
        return _auto(args.timeout)
    if args.cmd == "tally":
        return _tally(args.mode)
    if args.cmd == "seats":
        return _seats_cmd()
    return 2


if __name__ == "__main__":
    sys.exit(main())
