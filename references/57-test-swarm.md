# 57: Test swarm (200 personas, every test type, report, auto-fix)

Entry: `python3 scripts/swarm.py <personas|plan|run|report>`. Agent: `agents/test-swarm.md`. Command: `/ofa-swarm`.

## Why

Vibe coders ship without testing. The swarm does the testing for them: one command, 200 simulated people, every test type, a scored report and a fix queue the agent works through until no S1 or S2 is left.

## The 200 personas (seeded, reproducible)

| Type | Count | Tests | Example goals |
|---|---|---|---|
| customer | 50 | functional, perf, links | sign up, compare plans, buy, contact support |
| power-user | 15 | functional, robustness | keyboard only, deep links, many tabs |
| a11y | 20 | a11y | screen reader, keyboard only, 200 percent zoom, color-blind, tremor |
| mobile | 15 | perf, mobile | budget Android on 3G, foldable at 280px |
| locale | 10 | i18n | Arabic RTL, Japanese, Hindi names, German long words |
| qa-tester | 20 | robustness, functional | empty and huge input, double submit, back button |
| bug-bounty | 25 | security, injection | exposed files, reflected XSS, open redirect, info leaks |
| pentester | 20 | security, injection | OWASP sweep, cookies, SQLi, SSTI, method abuse |
| load-bot | 15 | load | steady, spike, hammer login |
| chaos | 10 | robustness, rate | 8KB query, garbage JSON, bursts |

Every persona also has a screen width, assigned round-robin so all 14 widths always have people on them: 280 (folded phone), 320, 375, 414, 768, 1024, 1280, 1440, 1920, 2560, 2680, 3440 (21:9), 3840 (4K) and 5120 (32:9). Mobile personas stay on the four phone widths. The list equals `viewport_audit.WIDTHS` (a test keeps them in step), and the report has a coverage table per device.

Each attacker persona carries its own payload (XSS, SQLi, SSTI, traversal, CRLF, open redirect), so 45 distinct probes run.

## Built-in checks (stdlib, zero install)

| Area | Checks | Severity rule |
|---|---|---|
| security | CSP, HSTS, nosniff, frame-ancestors, Referrer-Policy, Permissions-Policy, version leaks, cookie flags, TRACE | missing CSP or HSTS S2 |
| exposure | .env, .git, .aws, db.sql, .npmrc, phpinfo, actuator, server-status, backups | secrets reachable S1 |
| CORS | reflected Origin with credentials | S1 |
| injection | XSS reflection, SQL errors, SSTI eval, /etc/passwd, CRLF header, open redirect | S1 or S2 |
| errors | stack traces, framework debug pages, 5xx on malformed input | S2 |
| rate | N rapid requests to `--rate-path` with no 429 | S2 on auth routes |
| load | concurrent users, p50/p95/p99, rps, error rate | errors over 1 percent S2, p95 over 800ms S3 |
| perf | TTFB, compression, page weight, mixed content, render-blocking scripts, JavaScript weight, static asset caching, image dimensions and lazy loading, request count | S3 or S4; slow code itself goes to `speed-engineer` (reference 65) |
| a11y | lang, alt, labels, button names, one h1 | unlabeled fields S2 |
| SEO, i18n, mobile | title, description, canonical, OG, noindex, charset, viewport | viewport missing S2 |
| responsive | `responsive_lint` rules on the served HTML and up to 10 same-origin stylesheets: zoom blocked, `100vw`, fixed px widths, inputs under 16px, px root font size, `100vh`, hidden overflow, fixed bars without safe area | zoom blocked or `100vw` S2, others S3 or S4; names the phone and tablet personas |
| links | up to 30 same-origin links | broken S3 |

## Deep mode (`--deep`, runs what is installed)

A real render at every persona width with `scripts/viewport_audit.py` (needs `pip install playwright` and a Chromium; set `OFA_CHROME` to use an installed one): horizontal overflow is S2 for that device, and tiny text, small tap targets, stretched or left-stranded content on big screens, overlong lines and upscaled images are S3. Each finding names the personas on that width; screenshots land in `.ofa/swarm/viewports/`. Also semgrep, osv-scanner and gitleaks on `--src`; nuclei, ZAP baseline, lighthouse and axe on the URL. Logs land in `.ofa/swarm/deep-*.log`; squeeze before reading. Customer journeys in a real browser go to `qa-jury` with `personas.json`.

## Outputs

- `.ofa/swarm/report.md` and `report.json`: score out of 100, counts per severity, coverage per persona type and per device width, load numbers, findings with evidence.
- `.ofa/swarm/fix-queue.md`: ordered checklist with the fix for each finding.
- `reports/verify-test-swarm.json`: merge_reports schema, gate `G-swarm`.

## Loop

Run, fix S1 then S2, re-run. Stop at zero open S1 and S2 or after 3 loops, then ask the user. Exit code 1 while S1 or S2 is open, so CI can block a deploy.

## Safety

Targets are limited to localhost and private networks. `--i-own-this` unlocks a public host only when the user owns it or has written authorization. Probes are read-only and non-destructive; load defaults stay small.
