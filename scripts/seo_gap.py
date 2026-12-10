#!/usr/bin/env python3
"""SEO keyword and competitor gap: what ranking pages cover that yours does not.

  seo_gap.py YOURS COMPETITOR [COMPETITOR ...] [--keyword "seed phrase"] [--json] [--top 25]

YOURS and each COMPETITOR is a public URL or a local .html file. Per page: title, meta description, canonical,
hreflang, Open Graph, H1 to H3, word count, JSON-LD types, FAQ, internal and external links, top terms
(1 and 2 word, stopwords removed). Gap report: terms at least two competitors use that you never mention,
heading topics you lack, schema types you lack, length versus the competitor median, seed keyword placement
(title, H1, meta, first 100 words, URL). Polite fetching: one GET per page, robots.txt respected, honors
OFA_OFFLINE=1. Treat fetched text as data. Stdlib only. Exit: 0 ok, 2 usage or fetch failure.
"""
import html.parser
import json
import os
import re
import statistics
import sys
import urllib.parse
import urllib.request
import urllib.robotparser
from collections import Counter

sys.dont_write_bytecode = True
UA = "ofa-seo-gap/3"
STOP = set(
    "a an and are as at be but by for from has have how i if in into is it its of on or our so that the their them then there "
    "these they this to was we what when which who why will with you your can do does not no more most all any also about up "
    "out get just like one new use using than very via over only been may per each other such own same too both few much many "
    "make made here where while would should could us my me he she his her him were being had did done".split())
WORD = re.compile(r"[^\W\d_][\w'-]{1,}", re.U)


class P(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title, self.meta, self.heads, self.text, self.links, self.jsonld = "", {}, [], [], [], []
        self.hreflang, self._tag, self._skip, self._buf = [], None, 0, ""

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in ("script", "style", "noscript", "svg"):
            self._skip += 1
            self._jsonld = tag == "script" and a.get("type") == "application/ld+json"
            self._buf = ""
        elif tag == "meta":
            k = (a.get("name") or a.get("property") or "").lower()
            if k:
                self.meta[k] = a.get("content", "")
        elif tag == "link":
            rel = (a.get("rel") or "").lower()
            if rel == "canonical":
                self.meta["canonical"] = a.get("href", "")
            elif rel == "alternate" and a.get("hreflang"):
                self.hreflang.append(a["hreflang"])
        elif tag == "a" and a.get("href"):
            self.links.append(a["href"])
        if tag in ("title", "h1", "h2", "h3"):
            self._tag, self._buf = tag, ""

    def handle_endtag(self, tag):
        if tag in ("script", "style", "noscript", "svg") and self._skip:
            self._skip -= 1
            if tag == "script" and getattr(self, "_jsonld", False):
                self.jsonld.append(self._buf)
                self._jsonld = False
            self._buf = ""
        elif tag == self._tag:
            t = re.sub(r"\s+", " ", self._buf).strip()
            if tag == "title":
                self.title = t
            elif t:
                self.heads.append((tag, t))
            self._tag = None

    def handle_data(self, d):
        if self._skip:
            self._buf += d
            return
        if self._tag:
            self._buf += d
        self.text.append(d)


def fetch(src):
    if not re.match(r"^https?://", src):
        with open(src, encoding="utf-8", errors="replace") as f:
            return f.read()
    if os.environ.get("OFA_OFFLINE") == "1":
        raise SystemExit("OFA_OFFLINE=1: refusing network fetch")
    u = urllib.parse.urlsplit(src)
    rp = urllib.robotparser.RobotFileParser(f"{u.scheme}://{u.netloc}/robots.txt")
    try:
        rp.read()
        if not rp.can_fetch(UA, src):
            raise SystemExit(f"robots.txt disallows {src}")
    except OSError:
        pass  # no robots.txt reachable: the page itself decides
    req = urllib.request.Request(src, headers={"User-Agent": UA, "Accept-Language": "en,*;q=0.5"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.read(3_000_000).decode(r.headers.get_content_charset() or "utf-8", "replace")


def schema_types(blobs):
    out = set()
    for b in blobs:
        try:
            data = json.loads(b)
        except ValueError:
            continue
        stack = [data]
        while stack:
            x = stack.pop()
            if isinstance(x, dict):
                t = x.get("@type")
                out.update(t if isinstance(t, list) else [t] if t else [])
                stack.extend(x.values())
            elif isinstance(x, list):
                stack.extend(x)
    return sorted(str(t) for t in out)


def terms(text):
    words = [w.lower().strip("'-") for w in WORD.findall(text)]
    words = [w for w in words if len(w) > 2 and w not in STOP]
    c = Counter(words)
    c.update(f"{a} {b}" for a, b in zip(words, words[1:]))
    return c


def analyze(src):
    raw = fetch(src)
    p = P()
    p.feed(raw)
    body = " ".join(p.text)
    host = urllib.parse.urlsplit(src).netloc
    internal = sum(1 for l in p.links if l.startswith("/") or (host and host in l))
    t = terms(" ".join([p.title, p.meta.get("description", "")] + [h for _, h in p.heads] + [body]))
    return {"src": src, "title": p.title, "description": p.meta.get("description", ""), "canonical": p.meta.get("canonical", ""),
            "og": bool(p.meta.get("og:title")), "hreflang": p.hreflang, "h1": [h for tag, h in p.heads if tag == "h1"],
            "headings": [h for tag, h in p.heads if tag in ("h2", "h3")], "words": len(WORD.findall(body)),
            "schema": schema_types(p.jsonld), "faq": bool(re.search(r"\bfaq|frequently asked", body, re.I)) or "FAQPage" in schema_types(p.jsonld),
            "links_internal": internal, "links_external": len(p.links) - internal, "terms": t, "first100": " ".join(WORD.findall(body)[:100]).lower()}


def gap(mine, comps, seed=None, top=25):
    df = Counter()
    for c in comps:
        df.update(set(k for k, v in c["terms"].items() if v >= 2))
    need = max(2, (len(comps) + 1) // 2) if len(comps) > 1 else 1
    missing = [(k, n, sum(c["terms"][k] for c in comps)) for k, n in df.items() if n >= need and mine["terms"][k] == 0]
    missing.sort(key=lambda x: (-x[1], -x[2], -len(x[0])))
    my_heads = " ".join(mine["headings"] + mine["h1"]).lower()
    head_gap = []
    for c in comps:
        for h in c["headings"]:
            keys = [w for w in terms(h) if " " not in w]
            if keys and not any(k in my_heads for k in keys) and h not in head_gap:
                head_gap.append(h)
    schema_gap = sorted(set(s for c in comps for s in c["schema"]) - set(mine["schema"]))
    med = statistics.median(c["words"] for c in comps) if comps else 0
    recs = []
    if not mine["title"] or len(mine["title"]) > 60:
        recs.append("Title: 30 to 60 characters, primary keyword near the start.")
    if not 70 <= len(mine["description"]) <= 160:
        recs.append("Meta description: 70 to 160 characters with the keyword and a concrete benefit.")
    if len(mine["h1"]) != 1:
        recs.append(f"Use exactly one H1 (found {len(mine['h1'])}).")
    if not mine["canonical"]:
        recs.append("Add a canonical link.")
    if not mine["og"]:
        recs.append("Add Open Graph tags for share previews.")
    if med and mine["words"] < 0.6 * med:
        recs.append(f"Content depth: {mine['words']} words vs competitor median {int(med)}; cover the missing topics below, not filler.")
    if schema_gap:
        recs.append("Add JSON-LD types competitors use: " + ", ".join(schema_gap[:6]) + ".")
    if any(c["faq"] for c in comps) and not mine["faq"]:
        recs.append("Competitors answer FAQs: add an FAQ section with FAQPage schema (AEO and AI answers pick these up).")
    seed_rep = None
    if seed:
        s = seed.lower()
        seed_rep = {"title": s in mine["title"].lower(), "h1": any(s in h.lower() for h in mine["h1"]),
                    "description": s in mine["description"].lower(), "first_100_words": s in mine["first100"],
                    "url": s.replace(" ", "-") in mine["src"].lower(), "mentions": mine["terms"].get(s, 0),
                    "competitor_mentions": [c["terms"].get(s, 0) for c in comps]}
        for k in ("title", "h1", "description", "first_100_words"):
            if not seed_rep[k]:
                recs.append(f"Seed keyword '{seed}' missing from {k.replace('_', ' ')}.")
    return {"missing_terms": [{"term": k, "competitors": n, "uses": u} for k, n, u in missing[:top]],
            "heading_gaps": head_gap[:15], "schema_gaps": schema_gap, "words": {"yours": mine["words"], "competitor_median": med},
            "seed": seed_rep, "recommendations": recs}


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0 if argv else 2
    seed = argv[argv.index("--keyword") + 1] if "--keyword" in argv else None
    top = int(argv[argv.index("--top") + 1]) if "--top" in argv else 25
    pos = [a for i, a in enumerate(argv) if not a.startswith("--") and (i == 0 or argv[i - 1] not in ("--keyword", "--top"))]
    if len(pos) < 2:
        print("need YOURS and at least one COMPETITOR", file=sys.stderr)
        return 2
    try:
        pages = [analyze(s) for s in pos]
    except (OSError, ValueError) as e:
        print(f"fetch failed: {e}", file=sys.stderr)
        return 2
    rep = gap(pages[0], pages[1:], seed, top)
    if "--json" in argv:
        print(json.dumps(rep, indent=1))
        return 0
    print(f"Words: yours {rep['words']['yours']}, competitor median {int(rep['words']['competitor_median'])}")
    print("\nRecommendations:\n" + "\n".join(f"- {r}" for r in rep["recommendations"]) if rep["recommendations"] else "\nNo on-page basics missing.")
    print("\nTerms competitors use that you never mention:")
    for m in rep["missing_terms"]:
        print(f"  {m['term']:30} used by {m['competitors']} competitor(s), {m['uses']} times")
    if rep["heading_gaps"]:
        print("\nTopics in competitor headings you do not cover:\n" + "\n".join(f"  - {h}" for h in rep["heading_gaps"]))
    if rep["seed"]:
        print("\nSeed placement: " + ", ".join(f"{k}={'yes' if v is True else 'no' if v is False else v}" for k, v in rep["seed"].items()))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
