#!/usr/bin/env python3
"""Deterministic task router for one-for-all (stdlib only).

  route.py "task text" [--json] [--stack php|next|wp|static] [--installed a,b,c] [--market XX] [--no-agents] [--explain]

Maps a free-text request (English plus common transliterated hints) to: mode, incident flag, ordered STAGES, and the specialists inside each stage.
Specialists inside one stage are independent -> run in parallel (separate agents). Stages are sync points: one-for-all merges
reports (scripts/merge_reports.py) before the next stage starts. prompt-forge ALWAYS runs first (intake). Security-master is always present for
build/audit/upgrade/deploy work (threat-model early, gate late); on a hack/incident it runs alone first (after prompt-forge).

Exit 0 = plan produced · 2 = usage error. Pure function of the input: same text -> same plan (unit-tested).
"""
import json
import re
import sys

# Specialists whose agent and references ship inside this skill (no separate install needed).
BUNDLED = {"mobile-master", "ai-engineering-master", "hardware-master"}

# id -> (skill name to invoke, standalone?, fallback if not installed)
# One skill per field: design-master (ui, web-motion, web-3d, creative), architecture-master (craft, backend-data),
# security-master (appsec, llm, learning), seo-playbook (seo, growth), legal-master (india, global), docs-master (core, academic).
SPECIALISTS = {
    "prompt-forge":           ("prompt-forge", True, "references/16-prompt-refinement.md (refine by hand with the always-on intake steps)"),
    "design-master":          ("design-master", True, "references/01a-checklist-plan-design-frontend.md (light version; install design-master for depth)"),
    "architecture-master":    ("architecture-master", True, "references/01b-checklist-backend-data-security.md (light version; install architecture-master for depth)"),
    "security-master":        ("security-master", True, "references/01b-checklist-backend-data-security.md (light version; install security-master for depth)"),
    "seo-playbook":           ("seo-playbook", True, "references/01c-checklist-performance-seo-a11y.md"),
    "legal-master":           ("legal-master", True, "references/01d-checklist-test-devops-legal-growth-launch.md (light version; state the limit)"),
    "docs-master":            ("docs-master", True, "references/01d-checklist-test-devops-legal-growth-launch.md"),
    "dsa-master":             ("dsa-master", True, "(none - solve with brute force first, then optimize, then test)"),
    "motion-director":        ("motion-director", True, "(none - deliver a storyboard and script only)"),
    "ecommerce-master":       ("ecommerce-master", True, "references/domains/ecommerce.md"),
    "devops-master":          ("devops-master", True, "references/domains/devops-deployment.md"),
    "qa-perf-a11y-master":    ("qa-perf-a11y-master", True, "references/01c-checklist-performance-seo-a11y.md + 01d"),
    "mobile-master":          ("mobile-master", False, "references/domains/mobile-apps.md"),
    "ai-engineering-master":  ("ai-engineering-master", False, "references/domains/ai-engineering.md"),
    "hardware-master":        ("hardware-master", False, "references/domains/hardware-firmware.md"),
}

# Stage order (sync points). Each specialist belongs to exactly one "home" stage; gates may also add a later stage.
STAGES = ["intake", "discover", "design", "build", "harden", "ship", "launch"]
HOME_STAGE = {
    "prompt-forge": "intake",           # always first: refine every prompt into .ofa/brief.md
    "security-master": "discover",      # threat model first; re-run in "harden" as the gate
    "legal-master": "discover",
    "docs-master": "discover",
    "design-master": "design",
    "motion-director": "design",
    "architecture-master": "design",    # decisions before code; backend-data area builds after approval
    "ecommerce-master": "build",
    "dsa-master": "build",
    "qa-perf-a11y-master": "harden",
    "seo-playbook": "harden",
    "devops-master": "ship",
    "mobile-master": "build",
    "ai-engineering-master": "build",
    "hardware-master": "build",
}
GATE_STAGE = {  # specialists that run a second time as a gate
    "security-master": "harden",
    "legal-master": "harden",
    "docs-master": "launch",
    "architecture-master": "harden",
    "seo-playbook": "launch",
}
# hard dependencies: A must finish (previous stage or same earlier) before B
DEPENDS = {
    "one-for-all": ["prompt-forge"],
    "ecommerce-master": ["architecture-master"],
    "qa-perf-a11y-master": ["design-master", "architecture-master", "ecommerce-master", "mobile-master", "ai-engineering-master", "hardware-master"],
    "mobile-master": ["architecture-master"],
    "devops-master": ["security-master", "qa-perf-a11y-master"],
}

# Input recognition only: a few Romanised Hindi words are matched so such prompts route correctly; no output text uses them.
# keyword weights: (regex, weight). Score >= THRESHOLD selects the specialist.
THRESHOLD = 2
K = {
    "security-master": [
        (r"\b(secur\w*|hack\w*|hacker\w*|breach\w*|malware|vulnerab\w*|owasp|xss|csrf|sql ?injection|injection|pentest|csp)\b", 2),
        (r"\b(rate[- ]?limit\w*|brute[- ]?force|ddos|bot(s| traffic)?|captcha|waf|firewall|harden\w*|secrets?|api key|token leak\w*)\b", 2),
        (r"\b(login|signup|sign[- ]?up|auth\w*|password|session|jwt|oauth|otp|2fa|mfa|upload\w*|webhook\w*|payment\w*|checkout|admin)\b", 1),
        (r"\b(bachana|bachao|surakshit|suraksha|chori|hack ho|hacked|attack\w*|exploit\w*)\b", 3),
        (r"\b(system prompt leak\w*|prompt leak\w*|data exfiltration|exfiltrat\w*|llm security|ai security|red[- ]?team\w*|jailbreak test\w*|ctf|ethical hacking|bug bounty)\b", 2),
    ],
    "legal-master": [
        (r"\b(legal|law|compliance|dpdp|gdpr|privacy|policy|policies|terms|t&c|refund polic\w*|cookie\w*|consent|grievance)\b", 2),
        (r"\b(gst|vat|fssai|apeda|dgft|legal metrology|trai|dlt|cert-?in|ccpa|cpra|coppa|hipaa|pci|ada|lgpd|pipeda|pdpa|consumer protection|dark pattern\w*|export docs?)\b", 2),
        (r"\b(kanoon|kanun|niyam|licen[cs]e|label\w*|claims?)\b", 1),
    ],
    "mobile-master": [
        (r"\b(mobile app|ios|android|iphone|swift|swiftui|kotlin|jetpack|flutter|react native|expo|testflight|app store|play store|play console|apk|aab|ipa)\b", 2),
        (r"\b(native app|store review|app review|push notification\w*|deep link\w*)\b", 1),
    ],
    "ai-engineering-master": [
        (r"\b(rag|retrieval|embedding\w*|vector (db|database|store)|llm|llmops|evals?|guardrails?|fine-?tun\w*|chatbot|agentic|ai agent\w*|ai feature\w*|prompt injection)\b", 2),
        (r"\b(openai|anthropic|gemini|langchain|llamaindex|pgvector|ragas|promptfoo)\b", 1),
    ],
    "hardware-master": [
        (r"\b(firmware|pcb|schematic|kicad|gerber\w*|esp32|stm32|nrf52|rp2040|arduino|microcontroller|mcu|bom|embedded|iot device|sensor\w*|wearable)\b", 2),
        (r"\b(circuit|breadboard|soldering|battery management|ota update|i2c|spi|uart|gpio|adc|pwm|servo|relay)\b", 1),
    ],
    "architecture-master": [
        (r"\b(architecture|architect\w*|system design|clean architecture|hexagonal|ports and adapters|domain[- ]driven|ddd|bounded contexts?|aggregates?|microservices?|monolith|modular monolith|dependency rule|coupling|cohesion)\b", 2),
        (r"\b(scalab\w*|scales? (to|this|up|out)|scaling|million users|\d+\s*(k|m|million) users|concurrent users|high availability|sharding|replication|partitioning|consistency|capacity (plan\w*|estimat\w*)|circuit breaker\w*|bulkhead\w*|resilien\w*|retry storm\w*|cascading failure\w*|chaos engineering)\b", 2),
        (r"\b(tech(nical)? debt|refactor\w*|legacy code|code smells?|characterization tests?|seams?|deep modules?|clean code|spaghetti|tangled)\b", 2),
        (r"\b(distributed|load balanc\w*|message queues?|event[- ]driven|cqrs|saga|idempotenc\w*|slo|back-of-the-envelope)\b", 1),
        (r"\b(backend|api|rest|graphql|endpoint\w*|server|service\w*|queue\w*|worker\w*|cron|redis|cache|caching|webhook\w*)\b", 2),
        (r"\b(database|db|schema|sql|mysql|postgres\w*|mariadb|migration\w*|index\w*|orm|prisma|drizzle|query|queries|transaction\w*)\b", 2),
        (r"\b(php|node|express|laravel|next ?api|fastify|nest\w*)\b", 1),
        (r"\b(file upload\w*|multipart|full[- ]?text search|pagination)\b", 2),
        (r"\b(saas|full[- ]?stack|web ?app|multi-?tenan\w*|admin panel)\b", 2),
        (r"\b(aws|gcp|google cloud|azure|ec2|s3|lambda|eks|gke|aks|cloud run|terraform|opentofu|pulumi|landing zone|finops|cloud cost\w*|cloud architecture|savings plan\w*|multi-?region)\b", 2),
    ],
    "ecommerce-master": [
        (r"\b(e-?commerce|store|shop|cart|checkout|catalog\w*|sku|inventory|stock|order\w*|razorpay|payment gateway|cod|upi|refund\w*|shipping|rto|ndr|coupon\w*|invoice\w*)\b", 2),
        (r"\b(woocommerce|shopify|product page|pdp|rfq|b2b export|stripe|cashfree|phonepe|paytm)\b", 2),
    ],
    "design-master": [
        (r"\b(design|ui|ux|layout|wireframe|figma|tailwind|theme|palette|colou?r\w*|typograph\w*|font\w*|dark mode|glassmorphism|redesign|premium|genz|gen z|landing page|homepage|component\w*|design system)\b", 2),
        (r"\b(website|web ?app|saas|dashboard|frontend|front-end|portfolio|storefront|admin panel)\b", 2),
        (r"\b(responsive|mobile[- ]first|hero|navbar|footer|pixel|modern look|look and feel|slop)\b", 1),
        (r"\b(ios finish|ios[- ]style|ios look|apple[- ]style|apple look|feels? like ios|iphone feel)\b", 2),
        (r"\b(lenis|gsap|scrolltrigger|scrollsmoother|react ?bits|smooth scroll\w*|scroll[- ]?trigger\w*|parallax|scroll animation\w*|magnetic|stagger|three\.?js|r3f|3d website|3d model|glb)\b", 2),
        (r"\b(poster|post|carousel|story|stories|thumbnail|banner|greeting|festival|ad creative|social media creative|instagram|linkedin post|cover|image prompt|creative\w*)\b", 2),
    ],
    "devops-master": [
        (r"\b(devops|ci/?cd|pipeline\w*|deploy\w*|hosting|hostinger|cpanel|vps|nginx|caddy|docker\w*|vercel|netlify|dns|ssl|tls|domain|cdn|rollback|github actions?|terraform|monitoring|uptime|backup\w*|server setup)\b", 2),
        (r"\b(release|go[- ]live|launch|production env\w*|staging)\b", 1),
    ],
    "qa-perf-a11y-master": [
        (r"\b(test\w*|qa|playwright|vitest|jest|unit tests?|e2e|regression|flaky|coverage|bug report|uat|test plan)\b", 2),
        (r"\b(accessib\w*|a11y|wcag|screen reader|aria|keyboard nav\w*|contrast)\b", 2),
        (r"\b(performance|speed|slow|lighthouse|core web vitals|lcp|inp|cls|page ?speed|load test\w*|k6|bundle size|optimi[sz]\w*)\b", 2),
        (r"\b(cross[- ]browser|device matrix|i18n|l10n|localis\w*|localiz\w*)\b", 1),
        (r"\b(jury|customer reviews?|customer panel|persona (test|review)\w*|ultra-?wide|230 ?px|every (device|screen size)|all devices)\b", 2),
    ],
    "seo-playbook": [
        (r"\b(seo|rank\w*|traffic|serp|google search|search console|gsc|sitemap|robots\.?txt|schema|json-?ld|backlink\w*|keyword\w*|geo|aeo|ai overview\w*|answer engine|show up in (ai|chatgpt|perplexity|google)|appear in (chatgpt|perplexity|ai)|chatgpt answers?|perplexity answers?|local seo|google business)\b", 2),
        (r"\b(meta tags?|og tags?|canonical|hreflang|core update|indexing|indexed)\b", 2),
        (r"\b(growth|cro|conversion rate|a/?b test\w*|experiment\w*|email (flow|lifecycle|marketing)|newsletter|drip|abandoned cart|retention|funnel|analytics plan|localiz\w*|localis\w*|i18n|l10n|translation\w*|multilingual)\b", 2),
    ],
    "docs-master": [
        (r"\b(docs?|documentation|prd|srs|brd|spec\w*|adr|erd|diagram\w*|sequence diagram|flowchart|wiring|runbook|handoff|sdlc|architecture doc\w*|readme|user manual)\b", 2),
        (r"\b(law register|dpia|privacy notice|mistake checklist)\b", 2),
        (r"\b(synopsis|project report|project guide|viva|uml|use case diagram|dfd|data flow diagram|activity diagram|class diagram|mca project|be project|mini project|major project|dissertation)\b", 2),
    ],
    "dsa-master": [
        (r"\b(dsa|data structures?|algorithms?|leetcode|codeforces|codechef|hackerrank|competitive programming|big-?o|time complexity|space complexity|dynamic programming|binary search|two pointers|sliding window|graph traversal|dijkstra|backtracking|interview prep\w*)\b", 2),
    ],
    "motion-director": [
        (r"\b(motion graphics?|video|reel|reels|promo|intro|explainer|kinetic|storyboard|voice[- ]?over|vo|sfx|render|mp4|remotion|after effects|3d animation)\b", 2),
    ],
    "prompt-forge": [
        (r"\b(prompt\w*|system prompt|claude\.md|agents\.md|rules file|meta-?prompt|prompt eval\w*|llm feature|ai feature|chatbot|rag)\b", 2),
        (r"\b(midjourney|sora|veo|suno|elevenlabs|gpt image|nano banana|flux)\b", 1),
    ],
}

MODE_RULES = [
    ("INCIDENT", r"\b(hacked|hack ho\w*|hack kar\w*|hacker ne|defaced|deface\w*|malware found|breach(ed)?|ransom\w*|spam links?|injected|suspicious (login|file)s?|site down due|under attack|ddos|credential leak\w*|keys? (leaked|exposed))\b"),
    ("HARDEN", r"\b(bachana|bachao|bachane|protect(ion)?|harden\w*|secure (my|the|this)|surakshit|suraksha|from hackers?|hacker se|against attacks?)\b"),
    ("GUIDE", r"\b(kya karna|kaise (start|shuru)|steps? (do i|to)|beginner|new to|what do i need|where to start|guide me|samajh nahi)\b"),
    ("AUDIT", r"\b(audit|review|check|scan|find (issues|bugs)|gap|health check|pre[- ]?launch|did i miss|kuch miss)\b"),
    ("UPGRADE", r"\b(upgrade|revamp|redesign|improve|make it better|premium|modernis\w*|modernize|refactor|optimi[sz]e)\b"),
    ("RESEARCH", r"\b(research|competitor\w*|trending|trends?|ideas?|benchmark|teardown)\b"),
    ("BUILD", r"\b(build|make|create|develop|design|banao|bana do|implement|add|setup|set up|write)\b"),
]
# fields whose work never ships code on its own: no always-on security/QA gate for them
NON_CODE = {"docs-master", "dsa-master", "prompt-forge", "motion-director", "seo-playbook", "legal-master"}
BUILDISH = {"BUILD", "AUDIT", "UPGRADE", "GUIDE", "HARDEN"}
CODE_HINT = re.compile(r"\b(site|website|web ?app|app|store|shop|api|backend|frontend|code|php|react|next|wordpress|wp|landing|dashboard|saas|portal|checkout|plugin|theme)\b", re.I)


def detect_mode(text):
    for name, rx in MODE_RULES:
        if re.search(rx, text, re.I):
            return name
    return "BUILD"


def score(text):
    out = {}
    for sid, rules in K.items():
        total, hits = 0, []
        for rx, w in rules:
            ms = re.findall(rx, text, re.I)
            if ms:
                total += w
                hits.append(re.sub(r"\s+", " ", " ".join(m if isinstance(m, str) else m[0] for m in ms[:3])).strip())
        out[sid] = (total, hits)
    return out


def plan(text, stack=None, installed=None):
    text = text or ""
    mode = detect_mode(text)
    incident = mode == "INCIDENT"
    sc = score(text)
    picked, why = {}, {}
    for sid, (s, hits) in sc.items():
        if s >= THRESHOLD:
            picked[sid] = s
            why[sid] = "keywords: " + ", ".join(h for h in hits if h)
    codey = bool(CODE_HINT.search(text))

    # --- always-on rules (the 'never miss' guarantees) ---
    if incident:
        picked["security-master"] = 99
        why["security-master"] = "incident: contain, preserve evidence, rotate secrets (runs alone first)"
        for extra, reason in (("devops-master", "restore from clean backup, rotate deploy keys, redeploy"),
                              ("legal-master", "breach notification duties per jurisdiction (e.g. GDPR 72h, CERT-In 6h, state breach laws)")):
            picked.setdefault(extra, 50)
            why.setdefault(extra, reason)
    elif mode == "HARDEN":
        picked["security-master"] = max(picked.get("security-master", 0), 99)
        why["security-master"] = "hardening lead: threat model, headers/CSP, authz, rate limits, secrets, dependency audit"
        for extra, reason in (("architecture-master", "rate limiting, authz on every route, validation, idempotency, safe errors (backend-data area)"),
                              ("devops-master", "WAF/CDN rules, TLS/HSTS, secrets, backups, monitoring/alerts, rollback"),
                              ("qa-perf-a11y-master", "security regression tests + proof the hardening did not break devices/a11y/perf")):
            picked.setdefault(extra, 50)
            why.setdefault(extra, reason)
    elif mode in BUILDISH and (codey or any(sid not in NON_CODE for sid in picked)):
        if "security-master" not in picked:
            picked["security-master"] = 1
            why["security-master"] = "always-on: security threat-model before build + gate before ship"
        if mode in {"BUILD", "UPGRADE", "AUDIT", "HARDEN"} and codey and "qa-perf-a11y-master" not in picked:
            picked["qa-perf-a11y-master"] = 1
            why["qa-perf-a11y-master"] = "always-on: verification gate (tests, a11y, performance)"
    if "ecommerce-master" in picked:
        for dep, reason in (("architecture-master", "ecommerce depends on API/DB design"),
                            ("legal-master", "store: consumer law, sales tax or VAT or GST, policy pages")):
            if dep not in picked:
                picked[dep] = 1
                why[dep] = "dependency: " + reason
    if stack in ("php", "wp") and "architecture-master" in picked:
        why["architecture-master"] += f"; stack={stack}"
    # prompt-forge runs at the start of every request (refines the raw prompt into .ofa/brief.md)
    # (incidents skip it: containment first, refine later)
    if not incident:
        picked["prompt-forge"] = max(picked.get("prompt-forge", 0), 100)
        why["prompt-forge"] = "always-on: refine the raw prompt first (intake), write .ofa/brief.md and .ofa/raw-request.md"
    else:
        picked.pop("prompt-forge", None)
        why.pop("prompt-forge", None)

    # --- install check ---
    inst = None if installed is None else set(installed)
    entries = []
    for sid in picked:
        skill, standalone, fallback = SPECIALISTS[sid]
        available = sid in BUNDLED or (standalone and (inst is None or sid in inst))
        entries.append({"id": sid, "skill": skill, "score": picked[sid], "why": why[sid],
                        "available": available, "fallback": None if available else fallback})

    # --- stages ---
    stage_map = {s: [] for s in STAGES}
    stage_map["intake"].append({"id": "one-for-all", "role": "orchestrator: intake, brain pass, research, plan, ledger"})
    for e in entries:
        if incident:
            stage = "discover" if e["id"] == "security-master" else ("build" if e["id"] == "devops-master" else "harden")
            stage_map[stage].append(e)
            continue
        stage_map[HOME_STAGE[e["id"]]].append(e)
        if e["id"] in GATE_STAGE and GATE_STAGE[e["id"]] != HOME_STAGE[e["id"]]:
            gate = dict(e)
            gate["role"] = "gate"
            stage_map[GATE_STAGE[e["id"]]].append(gate)
    stages = []
    for name in STAGES:
        items = stage_map[name]
        if not items:
            continue
        for it in items:
            if "id" in it and it["id"] in DEPENDS and not incident:
                it["after"] = [d for d in DEPENDS[it["id"]] if d in picked]
        stages.append({"stage": name, "parallel": [i["id"] for i in items] if name != "intake" else [], "items": items})
    # sequencing inside a stage when a dependency lives in the same stage -> split into waves
    for st in stages:
        ids = {i["id"] for i in st["items"]}
        for it in st["items"]:
            if it.get("after"):
                it["after"] = [d for d in it["after"] if d in ids]
        waves, done, rest = [], set(), list(st["items"])
        while rest:
            ready = [i for i in rest if all(d in done for d in i.get("after", []))]
            if not ready:  # cycle guard
                ready = rest[:]
            waves.append([i["id"] for i in ready])
            done.update(i["id"] for i in ready)
            rest = [i for i in rest if i not in ready]
        st["waves"] = waves
        st.pop("parallel", None)
    return {
        "input": text, "mode": mode, "incident": incident, "stack": stack,
        "specialists": [e["id"] for e in entries],
        "stages": stages,
        "rules": ["prompt-forge first on every request", "security-master early and again as gate (never skip)", "stages are sync points: merge reports before next stage",
                  "specialist wins on niche detail, one-for-all wins on cross-cutting gates",
                  "every specialist runs its own freshness gate before stating versions/laws/prices"],
    }


def render(p, explain=False):
    lines = [f"MODE: {p['mode']}" + ("  [INCIDENT - containment first]" if p["incident"] else "") + (f"  stack={p['stack']}" if p["stack"] else "")]
    for st in p["stages"]:
        lines.append(f"\n[{st['stage'].upper()}]")
        for wi, wave in enumerate(st["waves"], 1):
            tag = "parallel" if len(wave) > 1 else "single"
            lines.append(f"  wave {wi} ({tag}): " + ", ".join(wave))
        if explain:
            for it in st["items"]:
                if it["id"] == "one-for-all":
                    continue
                av = "" if it.get("available", True) else f"  [NOT INSTALLED -> fallback {it['fallback']}]"
                lines.append(f"    - {it['id']}{' (gate)' if it.get('role') == 'gate' else ''}: {it['why']}{av}")
    return "\n".join(lines)


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    text, stack, installed, as_json, explain, market = None, None, None, False, False, None
    i = 0
    try:
        while i < len(argv):
            a = argv[i]
            if a == "--json":
                as_json = True
            elif a == "--explain":
                explain = True
            elif a == "--no-agents":
                pass  # accepted for symmetry; plan is identical, only execution mode differs
            elif a == "--market":
                market = argv[i + 1].upper(); i += 1
            elif a == "--stack":
                stack = argv[i + 1].lower(); i += 1
            elif a == "--installed":
                installed = [x.strip() for x in argv[i + 1].split(",") if x.strip()]; i += 1
            elif a.startswith("--"):
                raise ValueError(f"unknown option {a}")
            else:
                text = a if text is None else text + " " + a
            i += 1
    except (IndexError, ValueError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    if text is None:
        print("error: task text required", file=sys.stderr)
        return 2
    if stack and stack not in ("php", "next", "wp", "static", "node"):
        print("error: --stack must be php|next|wp|static|node", file=sys.stderr)
        return 2
    p = plan(text, stack, installed)
    p["market"] = market or "auto"
    print(json.dumps(p, indent=2, ensure_ascii=False) if as_json else render(p, explain or True))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
