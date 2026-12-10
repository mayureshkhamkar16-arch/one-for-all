#!/usr/bin/env python3
"""Test swarm: 200 simulated personas run every kind of test against YOUR app, then a report and a fix queue.

  swarm.py personas [--count 200] [--seed 7] [--json]
  swarm.py plan  [--src DIR]
  swarm.py run   URL [--count 200] [--seed 7] [--users 20] [--requests 10] [--rate-path /]
                 [--src DIR] [--deep] [--out .ofa/swarm] [--i-own-this] [--timeout 8]
  swarm.py report [--out .ofa/swarm]

Personas: normal customers, power users, accessibility users, mobile and slow-network users, locale users,
QA edge-case testers, bug bounty hunters, pentesters, load bots and chaos agents (references/57).
Built-in checks need no install: security headers, exposed files, CORS, cookies, error leaks, injection
probes (XSS, SQLi, SSTI, traversal, CRLF, open redirect), rate limit, TRACE, load (p50/p95/p99, error rate),
performance, accessibility, SEO, i18n, broken links, robustness, responsive source rules (HTML and CSS).
Every persona has a screen width; the 200 cover all 14 from 280px (folded phone) to 5120px (32:9 ultra-wide).
--deep also renders the page at each of those widths (viewport_audit.py, Python Playwright) and runs the scanners it finds
(semgrep, osv-scanner, gitleaks on --src; nuclei, ZAP baseline, k6 on the URL; axe and lighthouse via npx).
Safety: only localhost and private-network targets unless --i-own-this (you own or are authorized to test it).
Writes .ofa/swarm/report.json, report.md, fix-queue.md and reports/verify-test-swarm.json (merge_reports schema).
Exit: 0 no open S1/S2, 1 open S1/S2, 2 usage or refused target.
"""
import concurrent.futures as cf
import html.parser
import importlib.util
import ipaddress
import json
import os
import random
import re
import shutil
import socket
import ssl
import statistics
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

sys.dont_write_bytecode = True
UA = "ofa-swarm/3 (+authorized self-test)"
MARK = "ofa7q9z"

# type -> (share of 200, test types, goal templates)
MIX = [
    ("customer", 50, ["functional", "perf", "links"], ["sign up and reach the first value", "find pricing and compare plans", "buy the cheapest item", "contact support", "read the docs page"]),
    ("power-user", 15, ["functional", "robustness"], ["open 10 tabs and switch fast", "use keyboard shortcuts only", "deep-link into a sub page"]),
    ("a11y", 20, ["a11y"], ["screen reader user", "keyboard-only user", "low-vision 200 percent zoom", "color-blind user", "tremor, large targets needed"]),
    ("mobile", 15, ["perf", "mobile"], ["budget Android on 3G", "iPhone on flaky train wifi", "foldable at 280px width"]),
    ("locale", 10, ["i18n"], ["Arabic RTL reader", "Japanese long-text user", "Hindi user with Devanagari name", "German user with long compound words"]),
    ("qa-tester", 20, ["robustness", "functional"], ["empty and huge inputs", "double submit", "back button mid-flow", "unicode and emoji in every field"]),
    ("bug-bounty", 25, ["security", "injection"], ["hunt exposed files", "hunt reflected XSS", "hunt open redirect", "hunt info leaks", "hunt CORS misconfig"]),
    ("pentester", 20, ["security", "injection"], ["OWASP A01 to A10 sweep", "auth and session flags", "SQL and template injection", "header and method abuse"]),
    ("load-bot", 15, ["load"], ["steady traffic", "spike after a launch tweet", "hammer the login route"]),
    ("chaos", 10, ["robustness", "rate"], ["8KB query string", "garbage JSON body", "burst of identical requests", "slow client"]),
]
# Same list as viewport_audit.WIDTHS (a test keeps them equal): folded phone to 32:9 super ultra-wide.
WIDTHS = [280, 320, 375, 414, 768, 1024, 1280, 1440, 1920, 2560, 2680, 3440, 3840, 5120]
PHONES = [w for w in WIDTHS if w <= 414]
HERE = os.path.dirname(os.path.abspath(__file__))


def device(w):
    cls = "mobile" if w <= 480 else "tablet" if w <= 1024 else "laptop" if w <= 1440 else "desktop" if w <= 2680 else "ultrawide"
    return f"{cls}-{w}"


PAYLOADS = {
    "xss": ['<script>{m}</script>', '"><svg onload={m}>', "'{m}'><img src=x>", "javascript:{m}"],
    "sqli": ["1'", "1\" OR \"1\"=\"1", "1 AND SLEEP(0)--", "' UNION SELECT NULL--"],
    "ssti": ["{{7*191}}", "${7*191}", "<%= 7*191 %>"],
    "traversal": ["../../../../etc/passwd", "..%2f..%2f..%2f..%2fetc%2fpasswd"],
    "crlf": ["%0d%0aX-Ofa-Injected:%20yes"],
    "redirect": ["https://evil.example/", "//evil.example/"],
}
EXPOSED = ["/.env", "/.git/HEAD", "/.git/config", "/.svn/entries", "/.DS_Store", "/config.json", "/backup.zip",
           "/db.sql", "/phpinfo.php", "/server-status", "/actuator/env", "/wp-config.php.bak", "/.aws/credentials",
           "/debug", "/.npmrc", "/docker-compose.yml"]
EXPOSED_SIGN = {"/.env": r"^[A-Z_]+=", "/.git/HEAD": r"^ref: ", "/.git/config": r"\[core\]", "/.aws/credentials": r"aws_access_key_id",
                "/phpinfo.php": r"phpinfo|PHP Version", "/actuator/env": r"propertySources", "/server-status": r"Apache Server Status",
                "/db.sql": r"CREATE TABLE|INSERT INTO", "/.npmrc": r"_authToken|registry", "/docker-compose.yml": r"services:"}
LEAK_RX = re.compile(r"Traceback \(most recent call last\)|at [a-z]+\.[A-Za-z.]+\(.*\.java:\d+\)|Exception in thread|"
                     r"node_modules/|/var/www/|SQL syntax|ORA-\d{5}|Warning: (mysqli|pg_)|Stack trace:|"
                     r"DEBUG = True|Werkzeug Debugger|Whoops!|SQLSTATE\[", re.I)
SQL_ERR = re.compile(r"SQL syntax|SQLSTATE|ORA-\d{5}|syntax error at or near|unterminated quoted string|sqlite3?\.|mysql_fetch", re.I)
FIX = {
    "headers": "Set CSP, HSTS (HTTPS), X-Content-Type-Options nosniff, frame-ancestors or X-Frame-Options, Referrer-Policy, Permissions-Policy at the edge or middleware (references/domains/security.md).",
    "version-leak": "Remove version numbers from Server and X-Powered-By headers.",
    "exposed": "Block dot-files, backups and debug routes at the web server; move secrets out of the web root and rotate any secret that was reachable.",
    "cors": "Allow-list exact origins; never reflect Origin together with Allow-Credentials true; never pair * with credentials.",
    "cookie": "Set Secure, HttpOnly and SameSite=Lax or Strict on session cookies.",
    "leak": "Return a generic error page in production; log the stack trace server-side only.",
    "xss": "Escape output by context (HTML, attribute, URL, JS); add a strict CSP with nonces.",
    "sqli": "Use parameterized queries or the ORM query builder; never build SQL from strings.",
    "ssti": "Never render user input as a template; pass it as data to a sandboxed template.",
    "traversal": "Resolve paths against an allow-listed base directory and reject anything outside it.",
    "crlf": "Strip CR and LF from any value written into a response header.",
    "redirect": "Allow-list redirect targets or accept only relative paths.",
    "rate": "Add per-IP and per-account rate limits returning 429 with Retry-After on auth, forms and APIs.",
    "trace": "Disable the TRACE method at the server.",
    "load": "Profile the slow route, add caching and indexes, move heavy work to a queue, then re-run the load test.",
    "perf": "Enable gzip or brotli, cache static assets with long max-age and hashed names, cut page weight, defer scripts, size and lazy-load images; for slow code run speed.py (references/65).",
    "a11y": "Add lang, alt text, labels, accessible names and one h1; run axe for contrast (references/21).",
    "seo": "Add title, meta description, canonical, Open Graph tags and one h1 (references/domains/seo-master.md).",
    "i18n": "Declare lang, UTF-8 charset and dir=rtl for RTL locales.",
    "links": "Fix or redirect the broken internal links.",
    "robustness": "Validate input size and type at the boundary; return 4xx, never 5xx, for bad input.",
    "mobile": "Add a responsive viewport meta tag and test from 280px wide (references/21).",
    "responsive": "Use fluid layout (max-width, minmax, clamp), 16px inputs, 44px targets, never block zoom; cap content width on big screens; re-check every width from 280 to 5120 (references/21).",
}
# responsive_lint rules that change what a real device shows, and their swarm severity.
RL_SEV = {"RL-02": "S2", "RL-04": "S2", "RL-05": "S3", "RL-07": "S3", "RL-14": "S3", "RL-03": "S4", "RL-08": "S4", "RL-11": "S4"}


def personas(count=200, seed=7):
    rng = random.Random(seed)
    total = sum(m[1] for m in MIX)
    out, i = [], 0
    for kind, share, tests, goals in MIX:
        n = max(1, round(count * share / total))
        for k in range(n):
            if len(out) >= count:
                break
            i += 1
            # Round-robin, not random: every width from 280 to 5120 always has personas; mobile personas stay on phones.
            w = PHONES[k % len(PHONES)] if kind == "mobile" else WIDTHS[(i - 1) % len(WIDTHS)]
            p = {"id": f"P{i:03d}", "type": kind, "goal": goals[k % len(goals)], "tests": tests, "device": device(w), "width": w,
                 "network": rng.choice(["3g", "4g", "wifi", "fiber"]),
                 "locale": rng.choice(["en", "hi", "ar", "ja", "de", "es", "pt-BR", "fr", "zh-CN"])}
            if kind in ("bug-bounty", "pentester"):
                fam = rng.choice(list(PAYLOADS))
                p["attack"] = fam
                p["payload"] = rng.choice(PAYLOADS[fam]).replace("{m}", MARK)
            out.append(p)
    return out[:count]


def target_allowed(url, own):
    host = urllib.parse.urlsplit(url).hostname or ""
    if own:
        return True
    if host == "localhost" or host.endswith(".localhost"):
        return True
    try:
        infos = {ai[4][0] for ai in socket.getaddrinfo(host, None)}
        return all(ipaddress.ip_address(a.split("%")[0]).is_private or ipaddress.ip_address(a.split("%")[0]).is_loopback for a in infos)
    except (socket.gaierror, ValueError):
        return False


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None


def fetch(url, method="GET", headers=None, data=None, timeout=8):
    h = {"User-Agent": UA, **(headers or {})}
    req = urllib.request.Request(url, data=data, headers=h, method=method)
    opener = urllib.request.build_opener(NoRedirect, urllib.request.HTTPSHandler(context=ssl.create_default_context()))
    t0 = time.perf_counter()
    try:
        with opener.open(req, timeout=timeout) as r:
            body = r.read(400_000)
            return {"status": r.status, "headers": r.headers, "body": body.decode("utf-8", "replace"), "ms": (time.perf_counter() - t0) * 1000, "bytes": len(body)}
    except urllib.error.HTTPError as e:
        body = e.read(400_000) if e.fp else b""
        return {"status": e.code, "headers": e.headers, "body": body.decode("utf-8", "replace"), "ms": (time.perf_counter() - t0) * 1000, "bytes": len(body)}
    except (urllib.error.URLError, socket.timeout, ConnectionError, OSError) as e:
        return {"status": 0, "headers": {}, "body": "", "ms": (time.perf_counter() - t0) * 1000, "bytes": 0, "error": str(e)}


class Page(html.parser.HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags, self.links, self.imgs_no_alt, self.inputs, self.labels_for, self.h1 = [], set(), 0, [], set(), 0
        self.attrs_html, self.meta, self.title, self._in_title, self.buttons_empty, self._btn = {}, {}, "", False, 0, None
        self.css, self.scripts, self.imgs, self._head = [], [], [], False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self.tags.append(tag)
        if tag == "head":
            self._head = True
        elif tag == "body":
            self._head = False
        if tag == "script" and a.get("src"):
            self.scripts.append((a, self._head))
        if tag == "img":
            self.imgs.append(a)
        if tag == "html":
            self.attrs_html = a
        elif tag == "a" and a.get("href"):
            self.links.add(a["href"])
        elif tag == "img" and "alt" not in a:
            self.imgs_no_alt += 1
        elif tag in ("input", "select", "textarea") and a.get("type") not in ("hidden", "submit", "button"):
            self.inputs.append(a)
        elif tag == "label" and a.get("for"):
            self.labels_for.add(a["for"])
        elif tag == "h1":
            self.h1 += 1
        elif tag == "meta":
            k = (a.get("name") or a.get("property") or ("charset" if "charset" in a else "")).lower()
            if k:
                self.meta[k] = a.get("content", a.get("charset", ""))
        elif tag == "link":
            rel = (a.get("rel") or "").lower().split()
            if "canonical" in rel:
                self.meta["canonical"] = a.get("href", "")
            elif "stylesheet" in rel and a.get("href"):
                self.css.append(a["href"])
        elif tag == "title":
            self._in_title = True
        elif tag == "button":
            self._btn = bool(a.get("aria-label") or a.get("title"))

    def handle_endtag(self, tag):
        if tag == "head":
            self._head = False
        if tag == "title":
            self._in_title = False
        elif tag == "button" and self._btn is False:
            self.buttons_empty += 1
            self._btn = None

    def handle_data(self, d):
        if self._in_title:
            self.title += d
        if self._btn is False and d.strip():
            self._btn = True


class Swarm:
    def __init__(self, url, timeout=8):
        self.url, self.timeout, self.findings, self.stats = url.rstrip("/"), timeout, [], {}
        self.https = url.startswith("https://")

    def add(self, check, sev, title, evidence, personas_hit=()):
        self.findings.append({"id": f"SWARM-{len(self.findings) + 1:03d}", "check": check, "severity": sev, "title": title,
                              "evidence": evidence[:300], "fix": FIX.get(check, ""), "status": "open", "owner": "test-swarm",
                              "personas": list(personas_hit)})

    def get(self, path="", **k):
        return fetch(self.url + path, timeout=self.timeout, **k)

    def headers(self, home):
        h = home["headers"]
        need = {"content-security-policy": "S2", "x-content-type-options": "S3", "referrer-policy": "S4", "permissions-policy": "S4"}
        if self.https:
            need["strict-transport-security"] = "S2"
        for name, sev in need.items():
            if not h.get(name):
                self.add("headers", sev, f"Missing {name} header", f"GET / -> no {name}")
        csp = (h.get("content-security-policy") or "").lower()
        if not h.get("x-frame-options") and "frame-ancestors" not in csp:
            self.add("headers", "S3", "Clickjacking: no X-Frame-Options or frame-ancestors", "GET / headers")
        for name in ("server", "x-powered-by"):
            v = h.get(name) or ""
            if re.search(r"\d+\.\d+", v):
                self.add("version-leak", "S3", f"{name} header leaks a version", f"{name}: {v}")
        for c in (h.get_all("set-cookie") if hasattr(h, "get_all") else None) or []:
            low = c.lower()
            miss = [f for f in ("httponly", "samesite") if f not in low] + (["secure"] if self.https and "secure" not in low else [])
            if miss:
                self.add("cookie", "S2" if "httponly" in miss else "S3", f"Cookie missing {', '.join(miss)}", c.split(";")[0][:40] + "; ...")

    def exposed(self, ph):
        for path in EXPOSED:
            r = self.get(path)
            sign = EXPOSED_SIGN.get(path)
            if r["status"] == 200 and r["bytes"] and (not sign or re.search(sign, r["body"], re.M)):
                sev = "S1" if path in ("/.env", "/.git/config", "/.git/HEAD", "/.aws/credentials", "/db.sql", "/.npmrc") else "S2"
                self.add("exposed", sev, f"Exposed file or route {path}", f"GET {path} -> 200, {r['bytes']} bytes", ph)

    def cors(self, ph):
        r = self.get("/", headers={"Origin": "https://evil.example"})
        acao, acac = r["headers"].get("access-control-allow-origin", ""), (r["headers"].get("access-control-allow-credentials") or "").lower()
        if acao == "https://evil.example" and acac == "true":
            self.add("cors", "S1", "CORS reflects any origin with credentials", "Origin: evil.example echoed, credentials true", ph)
        elif acao == "https://evil.example":
            self.add("cors", "S3", "CORS reflects any origin", "Origin: evil.example echoed", ph)

    def leaks(self, ph):
        for path in (f"/{MARK}-missing", "/%ff%fe", "/?id[]=1&id=%00"):
            r = self.get(path)
            m = LEAK_RX.search(r["body"])
            if m or r["status"] >= 500:
                self.add("leak" if m else "robustness", "S2", "Error page leaks internals" if m else f"Server error on malformed path {path}",
                         f"GET {path} -> {r['status']} {m.group(0) if m else ''}", ph)

    def inject(self, persona):
        fam, pl = persona["attack"], persona["payload"]
        q = urllib.parse.quote(pl, safe="%") if fam != "crlf" else pl
        params = {"redirect": ["next", "url", "redirect", "return_to"], "traversal": ["file", "path", "page"]}.get(fam, ["q", "search", "id"])
        for prm in params:
            r = self.get(f"/?{prm}={q}")
            body, hdr = r["body"], r["headers"]
            hit = None
            if fam == "xss" and MARK in body and (f"<script>{MARK}" in body or f"onload={MARK}" in body or f"'{MARK}'>" in body):
                hit = ("S1", "Reflected XSS: payload rendered unescaped")
            elif fam == "sqli" and SQL_ERR.search(body):
                hit = ("S1", "SQL error on injected quote (likely SQL injection)")
            elif fam == "ssti" and "1337" in body and "7*191" not in body:
                hit = ("S1", "Server-side template injection: 7*191 evaluated to 1337")
            elif fam == "traversal" and re.search(r"root:.*:0:0:", body):
                hit = ("S1", "Path traversal reads /etc/passwd")
            elif fam == "crlf" and hdr.get("x-ofa-injected"):
                hit = ("S2", "CRLF header injection")
            elif fam == "redirect" and r["status"] in (301, 302, 303, 307, 308) and "evil.example" in (hdr.get("location") or ""):
                hit = ("S2", "Open redirect to an external host")
            if hit:
                self.add(fam, hit[0], hit[1], f"GET /?{prm}=<{fam} payload> -> {r['status']}", [persona["id"]])
                return False
        return True

    def rate(self, path, n=30):
        codes = [fetch(self.url + path, timeout=self.timeout)["status"] for _ in range(n)]
        if 429 not in codes:
            self.add("rate", "S3" if path == "/" else "S2", f"No rate limit on {path}: {n} rapid requests, no 429", f"status codes seen: {sorted(set(codes))}")
        return codes

    def trace(self):
        r = self.get("/", method="TRACE")
        if r["status"] == 200 and "TRACE" in r["body"][:200].upper():
            self.add("trace", "S3", "TRACE method enabled", "TRACE / -> 200 echo")

    def load(self, users, requests):
        lat, errs = [], 0

        def one(_):
            return fetch(self.url + "/", timeout=self.timeout)

        t0 = time.perf_counter()
        with cf.ThreadPoolExecutor(max_workers=users) as ex:
            for r in ex.map(one, range(users * requests)):
                lat.append(r["ms"])
                errs += r["status"] == 0 or r["status"] >= 500
        wall = time.perf_counter() - t0
        lat.sort()
        q = lambda p: round(lat[min(len(lat) - 1, int(len(lat) * p))], 1)
        s = {"requests": len(lat), "users": users, "rps": round(len(lat) / wall, 1), "p50_ms": q(0.5), "p95_ms": q(0.95),
             "p99_ms": q(0.99), "mean_ms": round(statistics.mean(lat), 1), "error_rate": round(errs / len(lat), 4)}
        self.stats["load"] = s
        if s["error_rate"] > 0.01:
            self.add("load", "S2", f"Load: {s['error_rate']:.1%} errors at {users} concurrent users", json.dumps(s))
        if s["p95_ms"] > 800:
            self.add("load", "S3", f"Load: p95 {s['p95_ms']}ms over the 800ms budget", json.dumps(s))
        return s

    def page_checks(self, home):
        h, body = home["headers"], home["body"]
        self.stats["ttfb_ms"], self.stats["page_bytes"] = round(home["ms"], 1), home["bytes"]
        enc = (h.get("content-encoding") or "").lower()
        if home["bytes"] > 1400 and enc not in ("gzip", "br", "zstd", "deflate"):
            self.add("perf", "S3", "Home page served without compression", f"{home['bytes']} bytes, content-encoding: {enc or 'none'}")
        if home["ms"] > 800:
            self.add("perf", "S3", f"Slow first byte: {home['ms']:.0f}ms", "GET /")
        if home["bytes"] > 500_000:
            self.add("perf", "S3", "Home HTML over 500KB", f"{home['bytes']} bytes")
        if "html" not in (h.get("content-type") or "") and "<html" not in body[:500].lower():
            return None
        p = Page()
        p.feed(body)
        if not p.attrs_html.get("lang"):
            self.add("a11y", "S3", "<html> has no lang attribute", "screen readers guess the language")
        if p.imgs_no_alt:
            self.add("a11y", "S3", f"{p.imgs_no_alt} images without alt", "img tags missing alt")
        unlabeled = [i for i in p.inputs if not (i.get("aria-label") or i.get("aria-labelledby") or (i.get("id") in p.labels_for))]
        if unlabeled:
            self.add("a11y", "S2", f"{len(unlabeled)} form fields without a label", "input/select/textarea lacks label or aria-label")
        if p.buttons_empty:
            self.add("a11y", "S3", f"{p.buttons_empty} buttons without an accessible name", "button has no text or aria-label")
        if p.h1 != 1:
            self.add("seo", "S4", f"Page has {p.h1} h1 headings (want 1)", "GET /")
        if not p.title.strip():
            self.add("seo", "S3", "Missing <title>", "GET /")
        for m, sev in (("description", "S4"), ("og:title", "S4"), ("canonical", "S4")):
            if m not in p.meta:
                self.add("seo", sev, f"Missing {m}", "GET /")
        if "robots" in p.meta and "noindex" in p.meta["robots"].lower():
            self.add("seo", "S3", "Home page is noindex", p.meta["robots"])
        if "viewport" not in p.meta:
            self.add("mobile", "S2", "No responsive viewport meta tag", "mobile users get a desktop-width page")
        if "charset" not in p.meta and "utf-8" not in (h.get("content-type") or "").lower():
            self.add("i18n", "S4", "No UTF-8 charset declared", "GET /")
        if self.https and re.search(r'(src|href)="http://', body):
            self.add("perf", "S3", "Mixed content: http:// asset on an https page", "src or href with http://")
        return p

    def links(self, page, cap=30):
        base = urllib.parse.urlsplit(self.url)
        seen, broken = 0, []
        for href in sorted(page.links):
            u = urllib.parse.urljoin(self.url + "/", href)
            s = urllib.parse.urlsplit(u)
            if s.scheme not in ("http", "https") or s.netloc != base.netloc:
                continue
            seen += 1
            if seen > cap:
                break
            r = fetch(u.split("#")[0], timeout=self.timeout)
            if r["status"] >= 400 or r["status"] == 0:
                broken.append(f"{s.path or '/'} -> {r['status']}")
        if broken:
            self.add("links", "S3", f"{len(broken)} broken internal links", "; ".join(broken[:8]))

    def responsive(self, page, body, by_width, cap=10):
        """Static device check of the served HTML and same-origin CSS (responsive_lint rules that break real screens)."""
        spec = importlib.util.spec_from_file_location("ofa_responsive_lint", os.path.join(HERE, "responsive_lint.py"))
        rl = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(rl)
        hits = rl.lint_text("index.html", body)
        base = urllib.parse.urlsplit(self.url)
        for href in page.css[:cap]:
            u = urllib.parse.urljoin(self.url + "/", href)
            if urllib.parse.urlsplit(u).netloc != base.netloc:
                continue
            r = fetch(u, timeout=self.timeout)
            if r["status"] == 200:
                hits += rl.lint_text(urllib.parse.urlsplit(u).path or "style.css", r["body"])
        small = [pid for w, ids in by_width.items() if w <= 1024 for pid in ids]
        by_rule = {}
        for h in hits:
            if h["rule"] in RL_SEV:
                by_rule.setdefault(h["rule"], []).append(h)
        for rule, hs in sorted(by_rule.items()):
            where = ", ".join(f"{h['file']}:{h['line']}" for h in hs[:3])
            self.add("responsive", RL_SEV[rule], f"{rule} {hs[0]['message']}", f"{len(hs)} hit(s): {where}", small)

    def perf_assets(self, page, ph, cap=15):
        """What a user on a slow phone feels: blocking scripts, JS weight, caching, image layout and loading."""
        blocking = [a["src"] for a, in_head in page.scripts if in_head and not ({"defer", "async"} & set(a)) and a.get("type") != "module"]
        if blocking:
            self.add("perf", "S3", f"{len(blocking)} render-blocking script(s) in <head>", ", ".join(blocking[:5]), ph)
        no_dims = sum(1 for a in page.imgs if not (a.get("width") and a.get("height")) and "aspect" not in (a.get("style") or "") and "fill" not in a)
        if no_dims:
            self.add("perf", "S4", f"{no_dims} image(s) without width and height (layout shift)", "img without width/height", ph)
        eager = sum(1 for a in page.imgs[1:] if "loading" not in a)
        if eager >= 3:
            self.add("perf", "S4", f"{eager} images after the first load eagerly", 'add loading="lazy" (speed.py scan --fix)', ph)
        base = urllib.parse.urlsplit(self.url)
        assets = [a["src"] for a, _ in page.scripts] + list(page.css)
        if len(assets) > 25:
            self.add("perf", "S4", f"{len(assets)} script and stylesheet requests on the home page", "bundle or drop unused files", ph)
        js_bytes, cached, checked = 0, 0, 0
        for href in assets[:cap]:
            u = urllib.parse.urljoin(self.url + "/", href)
            if urllib.parse.urlsplit(u).netloc != base.netloc:
                continue
            r = fetch(u, timeout=self.timeout)
            if r["status"] != 200:
                continue
            checked += 1
            if href in [a["src"] for a, _ in page.scripts]:
                js_bytes += int(r["headers"].get("content-length") or r["bytes"])
            cc = (r["headers"].get("cache-control") or "").lower()
            m = re.search(r"max-age=(\d+)", cc)
            cached += "immutable" in cc or bool(m and int(m.group(1)) >= 86400)
        self.stats["js_bytes"] = js_bytes
        if js_bytes > 350_000:
            self.add("perf", "S3", f"JavaScript on the home page is {js_bytes // 1024}KB", "same-origin scripts; split by route and drop unused libraries (speed.py scan flags heavy imports)", ph)
        if checked and not cached:
            self.add("perf", "S3", "Static assets are not cached", f"0 of {checked} scripts/stylesheets send Cache-Control max-age of a day or more; use hashed names and immutable", ph)

    def viewports(self, out, by_width):
        """Real render at every persona width with scripts/viewport_audit.py (needs Python Playwright)."""
        argv = [sys.executable, os.path.join(HERE, "viewport_audit.py"), self.url, "--out", os.path.join(out, "viewports"),
                "--widths", ",".join(map(str, sorted(by_width)))]
        if os.environ.get("OFA_CHROME"):
            argv += ["--chrome", os.environ["OFA_CHROME"]]
        try:
            p = subprocess.run(argv, capture_output=True, text=True, timeout=900)
            results = json.loads(p.stdout)["results"] if p.returncode in (0, 1) else None
        except (subprocess.TimeoutExpired, OSError, ValueError, KeyError) as e:
            return {"exit": None, "error": str(e)[:300]}
        if results is None:
            return {"exit": p.returncode, "error": (p.stderr or p.stdout).strip()[-300:]}
        for r in results:
            if r["issues"]:
                sev = "S2" if any(i["severity"] == "error" for i in r["issues"]) else "S3"
                self.add("responsive", sev, f"Layout problems at {device(r['width'])}",
                         "; ".join(i["message"] for i in r["issues"]), by_width.get(r["width"], []))
        return {"exit": p.returncode, "log": os.path.join(out, "viewports")}

    def robustness(self, ph):
        r = self.get("/?q=" + "A" * 8192)
        if r["status"] >= 500:
            self.add("robustness", "S2", "8KB query string causes a server error", f"-> {r['status']}", ph)
        r = self.get("/", method="POST", headers={"Content-Type": "application/json"}, data=b'{"a":[1,2,')
        if r["status"] >= 500 and r["status"] != 501:  # 501 means POST is unsupported, not a crash
            self.add("robustness", "S3", "Malformed JSON body causes a server error", f"POST / -> {r['status']}", ph)


DEEP_URL = [("nuclei", ["nuclei", "-u", "{url}", "-silent", "-severity", "medium,high,critical"]),
            ("zap-baseline.py", ["zap-baseline.py", "-t", "{url}", "-I"]),
            ("lighthouse", ["npx", "--no-install", "lighthouse", "{url}", "--quiet", "--chrome-flags=--headless --no-sandbox", "--output=json", "--output-path=stdout"]),
            ("axe", ["npx", "--no-install", "@axe-core/cli", "{url}", "--exit"])]
DEEP_SRC = [("semgrep", ["semgrep", "--config", "auto", "--error", "--quiet", "{src}"]),
            ("osv-scanner", ["osv-scanner", "-r", "{src}"]),
            ("gitleaks", ["gitleaks", "detect", "--no-banner", "-s", "{src}"])]


def available_tools():
    have = {name: bool(shutil.which(cmd[0]) if cmd[0] != "npx" else shutil.which("npx")) for name, cmd in DEEP_URL + DEEP_SRC}
    have["k6"], have["playwright"] = bool(shutil.which("k6")), bool(shutil.which("npx"))
    have["viewport_audit (Python Playwright)"] = importlib.util.find_spec("playwright") is not None
    return have


def deep(url, src, out):
    res = {}
    for name, cmd in DEEP_URL + DEEP_SRC:
        if ("{src}" in cmd and not src) or not shutil.which(cmd[0]):
            continue
        argv = [c.replace("{url}", url).replace("{src}", src or ".") for c in cmd]
        try:
            p = subprocess.run(argv, capture_output=True, text=True, timeout=600)
            log = os.path.join(out, f"deep-{name}.log")
            with open(log, "w", encoding="utf-8") as f:
                f.write(p.stdout + p.stderr)
            res[name] = {"exit": p.returncode, "log": log}
        except (subprocess.TimeoutExpired, OSError) as e:
            res[name] = {"exit": None, "error": str(e)}
    return res


SEV_ORDER = {"S1": 0, "S2": 1, "S3": 2, "S4": 3}


def write_report(out, url, ps, sw, coverage, deep_res, devices=None):
    os.makedirs(out, exist_ok=True)
    fs = sorted(sw.findings, key=lambda f: SEV_ORDER[f["severity"]])
    counts = {s: sum(f["severity"] == s for f in fs) for s in SEV_ORDER}
    score = max(0, 100 - 25 * counts["S1"] - 10 * counts["S2"] - 3 * counts["S3"] - 1 * counts["S4"])
    rep = {"url": url, "personas": len(ps), "score": score, "counts": counts, "stats": sw.stats, "coverage": coverage,
           "devices": devices or {}, "deep": deep_res, "findings": fs}
    json.dump(rep, open(os.path.join(out, "report.json"), "w"), indent=2, default=str)
    lines = [f"# Test swarm report", "", f"Target: {url}  ", f"Personas: {len(ps)}  ", f"Score: {score}/100  ",
             f"Open: S1 {counts['S1']}, S2 {counts['S2']}, S3 {counts['S3']}, S4 {counts['S4']}", "",
             "## Coverage by persona type", "", "| Type | Personas | Passed | Blocked by a finding |", "|---|---|---|---|"]
    for t, c in coverage.items():
        lines.append(f"| {t} | {c['n']} | {c['passed']} | {c['n'] - c['passed']} |")
    if devices:
        lines += ["", "## Coverage by device (280px folded phone to 5120px ultra-wide)", "", "| Device | Personas | Passed | Blocked by a finding |", "|---|---|---|---|"]
        for d, c in sorted(devices.items(), key=lambda kv: int(kv[0].rsplit("-", 1)[1])):
            lines.append(f"| {d} | {c['n']} | {c['passed']} | {c['n'] - c['passed']} |")
    if sw.stats.get("load"):
        L = sw.stats["load"]
        lines += ["", "## Load", "", f"{L['requests']} requests, {L['users']} concurrent users, {L['rps']} rps, p50 {L['p50_ms']}ms, p95 {L['p95_ms']}ms, p99 {L['p99_ms']}ms, error rate {L['error_rate']:.2%}"]
    lines += ["", "## Findings", "", "| ID | Sev | Check | Title | Evidence |", "|---|---|---|---|---|"]
    lines += [f"| {f['id']} | {f['severity']} | {f['check']} | {f['title']} | {f['evidence'].replace('|', '/')} |" for f in fs]
    if deep_res:
        lines += ["", "## Deep scanners", ""] + [f"- {k}: exit {v.get('exit')} ({v.get('log', v.get('error', ''))})" for k, v in deep_res.items()]
    open(os.path.join(out, "report.md"), "w").write("\n".join(lines) + "\n")
    q = ["# Fix queue (S1 first; re-run swarm.py run after each batch, max 3 loops)", ""]
    for f in fs:
        q.append(f"- [ ] {f['severity']} {f['id']} {f['title']}: {f['fix']}")
    open(os.path.join(out, "fix-queue.md"), "w").write("\n".join(q) + "\n")
    os.makedirs("reports", exist_ok=True)
    blocking = counts["S1"] + counts["S2"]
    json.dump({"agent": "test-swarm", "stage": "verify", "status": "blocked" if blocking else "done",
               "findings": [{k: f[k] for k in ("id", "severity", "title", "evidence", "fix", "status", "owner")} for f in fs],
               "gates": {"G-swarm": "fail" if blocking else "pass"}}, open("reports/verify-test-swarm.json", "w"), indent=2)
    return rep


def run(url, count=200, seed=7, users=20, requests=10, rate_path="/", src=None, do_deep=False, out=".ofa/swarm", timeout=8):
    ps = personas(count, seed)
    sw = Swarm(url, timeout)
    home = sw.get("/")
    if home["status"] == 0:
        raise SystemExit(f"target unreachable: {home.get('error')}")
    by, by_width = {}, {}
    for p in ps:
        by.setdefault(p["type"], []).append(p["id"])
        by_width.setdefault(p["width"], []).append(p["id"])
    before = len(sw.findings)
    sw.headers(home)
    page = sw.page_checks(home)
    sw.exposed(by.get("bug-bounty", []))
    sw.cors(by.get("pentester", []))
    sw.leaks(by.get("bug-bounty", []))
    sw.trace()
    sw.robustness(by.get("qa-tester", []) + by.get("chaos", []))
    if page:
        sw.links(page)
        sw.responsive(page, home["body"], by_width)
        sw.perf_assets(page, by.get("mobile", []) + by.get("customer", []))
    passed = {p["id"]: sw.inject(p) for p in ps if "attack" in p}
    sw.rate(rate_path)
    sw.load(users, requests)
    vp = sw.viewports(out, by_width) if do_deep else None
    checks_by_type = {}
    for f in sw.findings[before:]:
        checks_by_type.setdefault(f["check"], 0)
        checks_by_type[f["check"]] += 1
    hit_map = {"functional": {"links", "robustness"}, "perf": {"perf", "load"}, "links": {"links"}, "robustness": {"robustness"},
               "a11y": {"a11y"}, "mobile": {"mobile", "perf", "responsive"}, "i18n": {"i18n"}, "security": {"headers", "exposed", "cors", "cookie", "leak", "version-leak", "trace"},
               "injection": set(PAYLOADS), "load": {"load"}, "rate": {"rate"}}
    named = {pid for f in sw.findings for pid in f["personas"]}
    coverage, devices = {}, {}
    for p in ps:
        if "attack" in p:
            ok = passed.get(p["id"], True)
        else:
            ok = not any(checks_by_type.get(chk) for t in p["tests"] for chk in hit_map.get(t, ()))
        for c in (coverage.setdefault(p["type"], {"n": 0, "passed": 0}), devices.setdefault(p["device"], {"n": 0, "passed": 0})):
            c["n"] += 1
            c["passed"] += ok and p["id"] not in named
    deep_res = deep(url, src, out) if do_deep else {}
    if vp:
        deep_res["viewport_audit"] = vp
    os.makedirs(out, exist_ok=True)
    json.dump(ps, open(os.path.join(out, "personas.json"), "w"), indent=1)
    return write_report(out, url, ps, sw, coverage, deep_res, devices)


def plan(src=None):
    have = available_tools()
    print("Test types run by swarm.py (built-in, zero install): functional, security headers, exposed files, CORS, cookies,")
    print("error leaks, XSS, SQLi, SSTI, traversal, CRLF, open redirect, rate limit, TRACE, load, perf, a11y, SEO, i18n, links, robustness, mobile, responsive (280 to 5120px).")
    print("\nDeep tools (run with --deep when present):")
    for k, v in sorted(have.items()):
        print(f"  {'found  ' if v else 'missing'} {k}")
    print("\nNormal-customer browser flows: hand personas.json to the qa-jury agent (Playwright) for click-through journeys.")


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    cmd, rest = argv[0], argv[1:]

    def opt(name, default, cast=str):
        if name in rest:
            i = rest.index(name)
            if i + 1 >= len(rest):
                raise SystemExit(f"{name} needs a value")
            return cast(rest[i + 1])
        return default

    if cmd == "personas":
        ps = personas(opt("--count", 200, int), opt("--seed", 7, int))
        if "--json" in rest:
            print(json.dumps(ps, indent=1))
        else:
            kinds = {}
            for p in ps:
                kinds[p["type"]] = kinds.get(p["type"], 0) + 1
            print(f"{len(ps)} personas: " + ", ".join(f"{k} {v}" for k, v in kinds.items()))
            print(f"{len({p['width'] for p in ps})} screen widths: " + ", ".join(map(str, sorted({p['width'] for p in ps}))) + " px")
        return 0
    if cmd == "plan":
        plan(opt("--src", None))
        return 0
    if cmd == "report":
        p = os.path.join(opt("--out", ".ofa/swarm"), "report.md")
        if not os.path.isfile(p):
            print("no report yet; run: swarm.py run URL", file=sys.stderr)
            return 2
        print(open(p).read())
        return 0
    if cmd == "run":
        url = next((a for a in rest if re.match(r"^https?://", a)), None)
        if not url:
            print("usage: swarm.py run http://localhost:3000 [options]", file=sys.stderr)
            return 2
        if not target_allowed(url, "--i-own-this" in rest):
            print(f"refused: {url} is not localhost or a private network. Re-run with --i-own-this only if you own it or have written authorization to test it.", file=sys.stderr)
            return 2
        rep = run(url, opt("--count", 200, int), opt("--seed", 7, int), opt("--users", 20, int), opt("--requests", 10, int),
                  opt("--rate-path", "/"), opt("--src", None), "--deep" in rest, opt("--out", ".ofa/swarm"), opt("--timeout", 8, float))
        c = rep["counts"]
        print(f"score {rep['score']}/100 | personas {rep['personas']} | S1 {c['S1']} S2 {c['S2']} S3 {c['S3']} S4 {c['S4']} | report {opt('--out', '.ofa/swarm')}/report.md")
        return 1 if c["S1"] + c["S2"] else 0
    print(f"unknown command: {cmd}", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
