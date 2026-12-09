#!/usr/bin/env python3
"""Mine the mistake ledgers into cross-domain instincts.

  instincts.py            # print cross-domain instincts (themes that recur across >=2 domains)
  instincts.py --rebuild  # rewrite the AUTO block in knowledge/instincts.md
  instincts.py --check    # exit 1 if the AUTO block is stale (use in CI)
  instincts.py --selftest

An instinct is a theme (a shared significant keyword) whose "avoid" rules appear in two or more
domain ledgers. Deterministic, stdlib only. This is how the suite's reflexes stay derived from
real recorded mistakes instead of being hand-wavy.
"""
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LEDGERS = ROOT / "knowledge" / "mistakes"
INSTINCTS = ROOT / "knowledge" / "instincts.md"
BEGIN = "<!-- AUTO:BEGIN cross-domain instincts (regenerate with scripts/instincts.py --rebuild) -->"
END = "<!-- AUTO:END -->"
STOP = set("the a an of to and or on in for with without into from by is are be no not every all any "
           "your their it its this that them when where which who use used using run add set get put "
           "per each only never always via over under out off then than as at if do does done you we "
           "server client side real new old same more most less check avoid why title source tag date "
           "test expect reject value values data code file files page pages make ensure keep".split())


def parse():
    rules = []
    for f in sorted(LEDGERS.glob("*.md")):
        domain = f.stem
        for line in f.read_text(encoding="utf-8").splitlines():
            m = re.match(r"-\s*title:\s*(.*?)\s*\|.*?avoid:\s*(.*?)\s*\|.*?check:\s*(.*?)\s*\|", line)
            if m:
                rules.append({"domain": domain, "title": m.group(1), "avoid": m.group(2), "check": m.group(3)})
    return rules


def keywords(text):
    return {w for w in re.findall(r"[a-z0-9][a-z0-9+-]{2,}", text.lower()) if w not in STOP}


def instincts():
    rules = parse()
    theme = defaultdict(lambda: {"domains": set(), "avoid": "", "check": ""})
    for r in rules:
        for kw in keywords(r["title"] + " " + r["avoid"]):
            t = theme[kw]
            t["domains"].add(r["domain"])
            if len(r["avoid"]) > len(t["avoid"]):
                t["avoid"], t["check"] = r["avoid"], r["check"]
    cross = [(kw, v) for kw, v in theme.items() if len(v["domains"]) >= 2]
    cross.sort(key=lambda kv: (-len(kv[1]["domains"]), kv[0]))
    return cross


def render(cross):
    lines = [BEGIN]
    for kw, v in cross[:20]:
        doms = ", ".join(sorted(v["domains"]))
        lines.append(f"- **{kw}** ({doms}): {v['avoid']}. Check: {v['check']}")
    lines.append(END)
    return "\n".join(lines)


def rebuild():
    text = INSTINCTS.read_text(encoding="utf-8")
    block = render(instincts())
    new = re.sub(re.escape(BEGIN) + r".*?" + re.escape(END), block, text, flags=re.S)
    INSTINCTS.write_text(new, encoding="utf-8")
    print(f"rebuilt: {block.count(chr(10)) - 1} cross-domain instincts")


def check():
    cur = INSTINCTS.read_text(encoding="utf-8")
    want = render(instincts())
    m = re.search(re.escape(BEGIN) + r".*?" + re.escape(END), cur, re.S)
    stale = (m.group(0) if m else "") != want
    print("instincts AUTO block:", "STALE (run --rebuild)" if stale else "current")
    return 1 if stale else 0


def _selftest():
    rules = parse()
    cross = instincts()
    ok = len(rules) > 20 and len(cross) >= 3
    print(f"  parsed {len(rules)} ledger rules, {len(cross)} cross-domain instincts")
    print("instincts selftest:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


def main(argv):
    if "--selftest" in argv:
        return _selftest()
    if "--rebuild" in argv:
        rebuild()
        return 0
    if "--check" in argv:
        return check()
    for kw, v in instincts()[:20]:
        print(f"{kw:16} [{', '.join(sorted(v['domains']))}] {v['avoid']}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
