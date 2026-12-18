#!/usr/bin/env python3
"""Deterministic task router for one-for-all (stdlib only).

  route.py "task text" [--json] [--stack php|next|wp|static] [--installed a,b,c] [--market XX] [--no-agents] [--explain]

Maps a free-text request (English plus common transliterated hints) to: mode, incident flag, ordered STAGES, and the specialists inside each stage.
Specialists inside one stage are independent -> run in parallel (separate agents). Stages are sync points: one-for-all merges
reports (scripts/merge_reports.py) before the next stage starts. Security-master is ALWAYS present for build/audit/upgrade/deploy
work (threat-model early, gate late); on a hack/incident it runs alone first.

Exit 0 = plan produced · 2 = usage error. Pure function of the input: same text -> same plan (unit-tested).
"""
import json
import re
import glob
import os
import sys

# Specialists whose agent and references ship inside this skill (no separate install needed).
BUNDLED = {"legal-compliance", "mobile-master", "ai-engineering-master", "cloud-finops-master", "hardware-master", "growth-master"}

# id -> (skill name to invoke, standalone?, fallback domain file if not installed)
SPECIALISTS = {
    "security-master":        ("security-master", True, "references/domains/security.md"),
    "legal-compliance":       ("legal-compliance", False, "references/09-legal-compliance.md (+ standalone skill legal-india when market is IN)"),
    "backend-data-master":    ("backend-data-master", True, "references/domains/backend-architecture.md + database.md"),
    "ecommerce-master":       ("ecommerce-master", True, "references/domains/ecommerce.md"),
    "design-master":          ("design-master", True, "references/domains/design.md + 04/36/37/38/39/40/66"),
    "design-critic":          ("design-critic", True, "agents/design-critic.md + 36/37"),
    "design-jury":            ("design-jury", True, "agents/design-jury.md"),
    "legal-jury":             ("legal-jury", True, "agents/legal-jury.md + 41"),
    "security-jury":          ("security-jury", True, "agents/security-jury.md + 41"),
    "product-jury":           ("product-jury", True, "agents/product-jury.md + 41"),
    "code-review-jury":       ("code-review-jury", True, "agents/code-review-jury.md + 41"),
    "launch-jury":            ("launch-jury", True, "agents/launch-jury.md + 41"),
    "pricing-jury":           ("pricing-jury", True, "agents/pricing-jury.md + 41"),
    "ux-research-jury":       ("ux-research-jury", True, "agents/ux-research-jury.md + 41"),
    "qa-jury":                ("qa-jury", True, "agents/qa-jury.md + 41"),
    "reverse-engineer":       ("reverse-engineer", True, "agents/reverse-engineer.md + 42"),
    "benchmark-suite":        ("benchmark-suite", True, "agents/benchmark-suite.md + 43"),
    "red-team-self":          ("red-team-self", True, "agents/red-team-self.md"),
    "mcp-server":             ("mcp-server", True, "agents/mcp-server.md"),
    "project-memory":         ("project-memory", True, "agents/project-memory.md"),
    "figma-export":           ("figma-export", True, "agents/figma-export.md"),
    "research-streams":       ("research-streams", True, "agents/research-streams.md"),
    "changelog-auto":         ("changelog-auto", True, "agents/changelog-auto.md"),
    "observability-watchdog": ("observability-watchdog", True, "agents/observability-watchdog.md"),
    "brief-diff":             ("brief-diff", True, "agents/brief-diff.md"),
    "competitor-radar":       ("competitor-radar", True, "agents/competitor-radar.md"),
    "legal-change-alerts":    ("legal-change-alerts", True, "agents/legal-change-alerts.md"),
    "runbook-generator":      ("runbook-generator", True, "agents/runbook-generator.md"),
    "scaffold-from-screenshot": ("scaffold-from-screenshot", True, "agents/scaffold-from-screenshot.md"),
    "migration-safety":       ("migration-safety", True, "agents/migration-safety.md"),
    "integrations":           ("integrations", True, "agents/integrations.md"),
    "offline-mode":           ("offline-mode", True, "agents/offline-mode.md"),
    "visual-receipts":        ("visual-receipts", True, "agents/visual-receipts.md"),
    "test-swarm":             ("test-swarm", True, "agents/test-swarm.md + 57"),
    "speed-engineer":         ("speed-engineer", True, "agents/speed-engineer.md + 65 + 23"),
    "project-brain":          ("project-brain", True, "agents/project-brain.md + 58"),
    "slop-guard":             ("slop-guard", True, "agents/slop-guard.md + 59"),
    "seo-gap":                ("seo-gap", True, "agents/seo-gap.md + domains/seo-master.md"),
    "self-update":            ("self-update", True, "agents/self-update.md + 61"),
    "skill-finder":           ("skill-finder", True, "agents/skill-finder.md + library/INDEX.md"),
    "devops-master":          ("devops-master", True, "references/domains/devops-deployment.md"),
    "qa-perf-a11y-master":    ("qa-perf-a11y-master", True, "references/01c-checklist-performance-seo-a11y.md + 01d"),
    "seo-playbook":           ("seo-playbook", True, "references/domains/seo-master.md + 68"),
    "audit":                  ("audit", True, "agents/audit.md + 67"),
    "docs-master":            ("docs-master", True, "references/domains/sdlc-docs.md"),
    "motion-master":          ("motion-master", True, "references/06-motion-3d-sfx-playbook.md"),
    "creative-studio":        ("creative-studio", True, "references/domains/graphics.md"),
    "prompt-forge":           ("prompt-forge", True, "references/domains/prompt-forge.md"),
    "lenisap-bits":           ("lenisap-bits", True, "references/domains/lenisap-bits.md"),
    "mobile-master":          ("mobile-master", False, "references/domains/mobile-apps.md"),
    "ai-engineering-master":  ("ai-engineering-master", False, "references/domains/ai-engineering.md"),
    "cloud-finops-master":    ("cloud-finops-master", False, "references/domains/cloud-finops.md"),
    "hardware-master":        ("hardware-master", False, "references/domains/hardware-firmware.md"),
    "growth-master":          ("growth-master", False, "references/domains/growth-lifecycle-i18n.md"),
    "grill-me":               ("grill-me", True, "agents/grill-me.md"),
    "spec-writer":            ("spec-writer", True, "agents/spec-writer.md + 64"),
    "spec-synth":             ("spec-synth", True, "agents/spec-synth.md"),
    "ticket-slicer":          ("ticket-slicer", True, "agents/ticket-slicer.md"),
    "spec-runner":            ("spec-runner", True, "agents/spec-runner.md + 64"),
    "slice-builder":          ("slice-builder", True, "agents/slice-builder.md + 63 + 64"),
    "tdd-loop":               ("tdd-loop", True, "agents/tdd-loop.md + 64"),
    "debug-loop":             ("debug-loop", True, "agents/debug-loop.md + 64"),
    "two-pass-review":        ("two-pass-review", True, "agents/two-pass-review.md + 63"),
    "language-reviewer":      ("language-reviewer", True, "agents/language-reviewer.md + rules/<lang>.md"),
    "doubt-reviewer":         ("doubt-reviewer", True, "agents/doubt-reviewer.md"),
    "deep-modules":           ("deep-modules", True, "agents/deep-modules.md"),
    "api-contract":           ("api-contract", True, "agents/api-contract.md"),
    "ci-pipeline":            ("ci-pipeline", True, "agents/ci-pipeline.md + 63"),
    "git-workflow":           ("git-workflow", True, "agents/git-workflow.md"),
    "context-curator":        ("context-curator", True, "agents/context-curator.md"),
    "source-verifier":        ("source-verifier", True, "agents/source-verifier.md"),
    "deprecation-planner":    ("deprecation-planner", True, "agents/deprecation-planner.md"),
    "devtools-check":         ("devtools-check", True, "agents/devtools-check.md"),
}

# Stage order (sync points). Each specialist belongs to exactly one "home" stage; gates may also add a later stage.
STAGES = ["intake", "discover", "design", "build", "harden", "ship", "launch"]
HOME_STAGE = {
    "security-master": "discover",      # threat model first; re-run in "harden" as the gate
    "legal-compliance": "discover",
    "docs-master": "discover",
    "design-master": "design",
    "design-critic": "design",
    "design-jury": "design",
    "legal-jury": "discover",
    "security-jury": "harden",
    "product-jury": "discover",
    "code-review-jury": "build",
    "launch-jury": "launch",
    "pricing-jury": "design",
    "ux-research-jury": "design",
    "qa-jury": "harden",
    "reverse-engineer": "discover",
    "benchmark-suite": "ship",
    "red-team-self": "harden",
    "mcp-server": "ship",
    "project-memory": "intake",
    "figma-export": "design",
    "research-streams": "discover",
    "changelog-auto": "ship",
    "observability-watchdog": "launch",
    "brief-diff": "intake",
    "competitor-radar": "discover",
    "legal-change-alerts": "harden",
    "runbook-generator": "ship",
    "scaffold-from-screenshot": "design",
    "migration-safety": "harden",
    "integrations": "ship",
    "offline-mode": "intake",
    "visual-receipts": "harden",
    "test-swarm": "harden",
    "speed-engineer": "harden",
    "project-brain": "intake",
    "slop-guard": "build",
    "seo-gap": "discover",
    "skill-finder": "intake",
    "self-update": "intake",
    "creative-studio": "design",
    "motion-master": "design",
    "lenisap-bits": "design",
    "backend-data-master": "build",
    "ecommerce-master": "build",
    "prompt-forge": "build",
    "qa-perf-a11y-master": "harden",
    "seo-playbook": "harden",
    "devops-master": "ship",
    "mobile-master": "build",
    "ai-engineering-master": "build",
    "hardware-master": "build",
    "cloud-finops-master": "design",
    "growth-master": "launch",
    "grill-me": "intake",
    "spec-writer": "discover",
    "spec-synth": "discover",
    "ticket-slicer": "design",
    "spec-runner": "build",
    "slice-builder": "build",
    "tdd-loop": "build",
    "debug-loop": "build",
    "two-pass-review": "harden",
    "language-reviewer": "harden",
    "doubt-reviewer": "harden",
    "deep-modules": "design",
    "api-contract": "design",
    "ci-pipeline": "ship",
    "git-workflow": "ship",
    "context-curator": "intake",
    "source-verifier": "build",
    "deprecation-planner": "build",
    "devtools-check": "harden",
    "audit": "harden",
}
GATE_STAGE = {  # specialists that run a second time as a gate
    "security-master": "harden",
    "legal-compliance": "harden",
    "docs-master": "launch",
    "cloud-finops-master": "ship",
}
# hard dependencies: A must finish (previous stage or same earlier) before B
DEPENDS = {
    "ecommerce-master": ["backend-data-master"],
    "qa-perf-a11y-master": ["design-master", "backend-data-master", "ecommerce-master", "mobile-master", "ai-engineering-master", "hardware-master"],
    "mobile-master": ["backend-data-master"],
    "devops-master": ["security-master", "qa-perf-a11y-master"],
}

# keyword weights: (regex, weight). Score >= THRESHOLD selects the specialist.
THRESHOLD = 2
K = {
    "security-master": [
        (r"\b(secur\w*|hack(?!athon)\w*|hacker\w*|breach\w*|malware|vulnerab\w*|owasp|xss|csrf|sql ?injection|injection|pentest|csp)\b", 2),
        (r"\b(rate[- ]?limit\w*|brute[- ]?force|ddos|bot(s| traffic)?|captcha|waf|firewall|harden\w*|secrets?|api key|token leak\w*)\b", 2),
        (r"\b(login|signup|sign[- ]?up|auth\w*|password|session|jwt|oauth|otp|2fa|mfa|upload\w*|webhook\w*|payment\w*|checkout|admin)\b", 1),
        (r"\b(protect (my|the|our)|hacked|attack\w*|exploit\w*|stolen data)\b", 3),
    ],
    "legal-compliance": [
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
    "cloud-finops-master": [
        (r"\b(aws|gcp|google cloud|azure|ec2|s3|lambda|eks|gke|aks|cloud run|terraform|opentofu|pulumi|landing zone|finops|cloud cost\w*|cloud architecture|savings plan\w*|multi-?region)\b", 2),
    ],
    "hardware-master": [
        (r"\b(firmware|pcb|schematic|kicad|gerber\w*|esp32|stm32|nrf52|rp2040|arduino|microcontroller|mcu|bom|embedded|iot device|sensor board|wearable)\b", 2),
        (r"\b(circuit|breadboard|soldering|battery management|ota update)\b", 1),
    ],
    "speed-engineer": [
        (r"\b(speed (it|this|up|my)|make (it|this|my \w+|the \w+) (fast|faster|quicker)|faster code|too slow|is slow|runs slow|slow (function|code|endpoint|api|script|loop|query|queries|page|site|app|website|build|server|response)\w*|hot ?path|profil(e|er|ing) (it|this|my|the)|cpu[- ](bound|heavy|profile)|bottleneck\w*|n\+1|latency|p95|optimi[sz]e (performance|speed|this code|the code|my code|it))\b", 2),
        (r"\b(slow|lag\w*|sluggish|perf\w*|speed)\b", 1),
    ],
    "test-swarm": [
        (r"\b(load[- ]?test\w*|stress[- ]?test\w*|swarm|bug[- ]?bount\w*|fake (users|customers)|(100|200|500|1000) (users|personas|customers)|test (everything|all|it all)|brutal\w* test\w*|pentest my)\b", 2),
    ],
    "skill-finder": [
        (r"\b(find (me )?(a |the )?(best )?skills?|which skills?|best skills?|skills? for (this|my|that|it)|search (for )?skills?|skill (finder|search|marketplace)|install (a |the )?skill|any skills? (for|that))\b", 2),
    ],
    "seo-gap": [
        (r"\b(keyword (research|gap)|competitor keywords?|content gap|serp|rank (higher|better|on google)|outrank\w*)\b", 2),
        (r"\brank (my|our|the|this) (site|website|page|store|shop|blog|app)\b", 2),
    ],
    "audit": [
        (r"\b(branch audit|pre[- ]?push|before (i |we )?push(ing)?|ready to (push|merge)|audit (my|the|this|our) (branch|code|codebase|repo\w*|project|changes)|deep[- ]?dive audit|code audit|audit deep)\b", 2),
    ],
    "grill-me": [
        (r"\b(grill (me|my|this|the)|stress[- ]test (my|the|this) (plan|idea|design)|poke holes|challenge my (plan|idea|design)|interview me)\b", 2),
    ],
    "spec-writer": [
        (r"\b(spec[- ]driven|write (a|the) spec|spec (first|before (any )?code)|acceptance criteria|success criteria)\b", 2),
    ],
    "spec-synth": [
        (r"\b((turn|convert) (this|the|our) (conversation|chat|discussion) into a spec|spec from (this|the|our) (conversation|chat|discussion))\b", 2),
    ],
    "ticket-slicer": [
        (r"\b(tracer[- ]bullet\w*|break (it|this|the (plan|spec|work)) (down )?into (tickets|issues|tasks)|split (it|this|the (plan|spec|work)) into (tickets|issues|tasks)|vertical slices?)\b", 2),
    ],
    "spec-runner": [
        (r"\b(implement (the|this|my) spec|implement (the|these|all) tickets|work (through|the) (the )?tickets)\b", 2),
    ],
    "slice-builder": [
        (r"\b(incremental(ly)? (build|implement\w*|deliver\w*)|thin slices?|one slice at a time|multi[- ]file (change|refactor)\w*)\b", 2),
    ],
    "tdd-loop": [
        (r"\b(tdd|test[- ]driven|test[- ]first|red[- ]green|tests? first|failing test first)\b", 2),
    ],
    "debug-loop": [
        (r"\b(debug\w*|root cause|flaky|intermittent\w*|repro\w*|stack ?trace|heisenbug|keeps (failing|crashing)|why (is|does) .{0,30}(fail|crash|break)\w*)\b", 2),
    ],
    "two-pass-review": [
        (r"\b(code review|review (my|this|the) (pr|diff|changes?|code|commits?|branch)|pull request review|review (the )?changes since)\b", 2),
    ],
    "language-reviewer": [
        (r"\b(idiomatic|non-?idiomatic|(python|go|golang|rust|java|kotlin|swift|ruby|php|typescript|javascript|c#|csharp|dart|sql) (code )?review|review (my|this|the) (python|go|rust|java|kotlin|swift|ruby|php|typescript|javascript|dart|sql) code|lint (my|this) code)\b", 2),
    ],
    "doubt-reviewer": [
        (r"\b(second opinion|sanity check|devil'?s advocate|adversarial review|challenge (this|the|my) decision|am i (wrong|missing something))\b", 2),
    ],
    "deep-modules": [
        (r"\b(deep modules?|shallow modules?|module (design|boundar\w*)|codebase design|design it twice|seams?|interface design)\b", 2),
    ],
    "api-contract": [
        (r"\b(api (design|contract)|rest(ful)? api|openapi|swagger|graphql schema|endpoint (design|naming)|idempoten\w*|pagination|api versioning|breaking changes?)\b", 2),
    ],
    "ci-pipeline": [
        (r"\b(ci|ci/?cd|cicd|github actions?|gitlab ci|continuous (integration|delivery|deployment)|preview deploy\w*)\b", 2),
    ],
    "git-workflow": [
        (r"\b(git (workflow|history|branch\w*|flow)|commit messages?|atomic commits?|semver|release tags?|trunk[- ]based|rebase|merge conflicts?|worktrees?)\b", 2),
    ],
    "context-curator": [
        (r"\b(claude\.md|agents\.md|cursorrules|rules file|context (window|budget|engineering)|agent keeps forgetting|project rules)\b", 2),
    ],
    "source-verifier": [
        (r"\b(official docs?|check the docs|according to (the )?docs|cite (the )?docs|deprecated api|version[- ]specific|latest (api|docs))\b", 2),
    ],
    "deprecation-planner": [
        (r"\b(deprecat\w*|sunset\w*|remove (the )?(old|legacy)|migrat\w* (off|away)|strangler|expand[- ](and[- ])?contract|backfill\w*|legacy (code|system|api))\b", 2),
    ],
    "devtools-check": [
        (r"\b(devtools|chrome devtools|console errors?|network tab|inspect (element|the dom)|in (a|the) real browser|browser check)\b", 2),
    ],
    "slop-guard": [
        (r"\b(ai[- ]?slop|slop|generic (look|design|ui)|looks? (ai|generic|template)|template[- ]?y|copy[- ]?paste code|duplicate code)\b", 2),
    ],
    "growth-master": [
        (r"\b(growth|cro|conversion rate|a/?b test\w*|experiment\w*|email (flow|lifecycle|marketing)|newsletter|drip|abandoned cart|retention|funnel|analytics plan|localiz\w*|localis\w*|i18n|l10n|translation\w*|multilingual)\b", 2),
    ],
    "backend-data-master": [
        (r"\b(backend|api|rest|graphql|endpoint\w*|server|service\w*|queue\w*|worker\w*|cron|redis|cache|caching|webhook\w*)\b", 2),
        (r"\b(database|db|schema|sql|mysql|postgres\w*|mariadb|migration\w*|index\w*|orm|prisma|drizzle|query|queries|transaction\w*)\b", 2),
        (r"\b(php|node|express|laravel|next ?api|fastify|nest\w*)\b", 1),
        (r"\b(file upload\w*|multipart|full[- ]?text search|pagination|idempotenc\w*)\b", 2),
    ],
    "ecommerce-master": [
        (r"\b(e-?commerce|store|shop|cart|checkout|catalog\w*|sku|inventory|stock|order\w*|razorpay|payment gateway|cod|upi|refund\w*|shipping|rto|ndr|coupon\w*|invoice\w*)\b", 2),
        (r"\b(woocommerce|shopify|product page|pdp|rfq|b2b export|stripe|cashfree|phonepe|paytm)\b", 2),
    ],
    "design-master": [
        (r"\b(design|ui|ux|layout|wireframe|figma|tailwind|theme|palette|colou?r\w*|typograph\w*|font\w*|dark mode|glassmorphism|redesign|premium|genz|gen z|landing page|homepage|component\w*|design system)\b", 2),
        (r"\b(responsive|mobile[- ]first|hero|navbar|nav ?bar|footer|pixel|modern look|look and feel|slop)\b", 1),
        (r"\b(overflow\w*|css|flexbox|grid layout|breakpoints?|z-index|spacing|misalign\w*|alignment|sticky header|scrollbar|layout shift)\b", 1),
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
    ],
    "seo-playbook": [
        (r"\b(seo|rank\w*|traffic|serp|google search|search console|gsc|sitemap|robots\.?txt|schema|json-?ld|backlink\w*|keyword\w*|geo|aeo|aio|ai overview\w*|ai mode|answer engine\w*|generative engine\w*|llms\.txt|ai visibility|local seo|google business)\b", 2),
        (r"\b(meta tags?|og tags?|canonical|hreflang|core update|indexing|indexed)\b", 2),
    ],
    "docs-master": [
        (r"\b(docs?|documentation|prd|srs|brd|spec\w*|adr|erd|diagram\w*|sequence diagram|flowchart|wiring|runbook|handoff|sdlc|architecture doc\w*|readme|user manual)\b", 2),
        (r"\b(law register|dpia|privacy notice|mistake checklist)\b", 2),
    ],
    "motion-master": [
        (r"\b(motion graphics?|video|reel|reels|promo|intro|explainer|kinetic|storyboard|voice[- ]?over|vo|sfx|render|mp4|remotion|after effects)\b", 2),
    ],
    "creative-studio": [
        (r"\b(poster|post|carousel|story|stories|thumbnail|banner|greeting|festival|ad creative|social media creative|instagram|linkedin post|cover|image prompt|creative\w*)\b", 2),
    ],
    "prompt-forge": [
        (r"\b(prompt\w*|system prompt|claude\.md|agents\.md|rules file|meta-?prompt|prompt eval\w*|llm feature|ai feature|chatbot|rag)\b", 2),
        (r"\b(midjourney|sora|veo|suno|elevenlabs|gpt image|nano banana|flux)\b", 1),
    ],
    "lenisap-bits": [
        (r"\b(lenis|gsap|scrolltrigger|scrollsmoother|react ?bits|smooth scroll\w*|scroll[- ]?trigger\w*|parallax|scroll animation\w*|magnetic|stagger|three\.?js|r3f|3d website)\b", 2),
    ],
}

MODE_RULES = [
    ("HACKATHON", r"\b(hackathon|hack[- ]?night|game jam|48 ?(h|hours?|hrs)|24 ?(h|hours?|hrs) (build|project)|buildathon|devpost)\b"),
    ("INCIDENT", r"\b(hacked|got hacked|was hacked|broke into|defaced|deface\w*|malware found|breach(ed)?|ransom\w*|spam links?|injected|suspicious (login|file)s?|site down due|under attack|ddos|credential leak\w*|keys? (leaked|exposed))\b"),
    ("HARDEN", r"\b(protect(ion)?|harden\w*|secure (my|the|this)|safe from|from hackers?|against attacks?)\b"),
    ("GUIDE", r"\b(how do i start|steps? (do i|to)|beginner|new to|what do i need|where to start|guide me|i do not understand)\b"),
    ("AUDIT", r"\b(audit|review|check|scan|find (issues|bugs)|gap|health check|pre[- ]?launch|did i miss)\b"),
    ("UPGRADE", r"\b(upgrade|revamp|redesign|improve|make it better|premium|modernis\w*|modernize|refactor|optimi[sz]e)\b"),
    ("RESEARCH", r"\b(research|competitor\w*|trending|trends?|ideas?|benchmark|teardown)\b"),
    ("BUILD", r"\b(build|make|create|develop|design|implement|add|setup|set up|write)\b"),
]
BUILDISH = {"BUILD", "AUDIT", "UPGRADE", "GUIDE", "HARDEN", "HACKATHON"}
CODE_HINT = re.compile(r"\b(site|website|web ?app|app|store|shop|api|backend|frontend|code|php|react|next|wordpress|wp|landing|dashboard|saas|portal|checkout|plugin|theme)\b", re.I)


# Scope: PIPELINE loads the staged pipeline (references/60); PIECE loads only the files the task and its connected parts need.
WHOLE_RX = re.compile(r"\b(entire|whole|complete|full|end[- ]to[- ]end|from scratch|start to (end|finish)|mvp)\b", re.I)
PRODUCT_RX = re.compile(r"\b(web ?app|mobile app|android app|ios app|apps?|website|saas|platform|store|shop|marketplace|portal|product|startup|game)\b", re.I)
MAKE_PRODUCT_RX = re.compile(r"\b(build|make|create|develop|want|need)\b.{0,40}\b(web ?app|mobile app|android app|ios app|app|website|saas|platform|store|marketplace|portal|game)\b"
                             r"|\b(web ?app|mobile app|app|website|saas|platform|store|marketplace|portal|game)\b.{0,30}\b(built|from scratch)\b", re.I)


# Commands to offer, in order: (pattern, commands). Brand and engine names are language-neutral, and the rank words
# cover common languages, so the same request in another language reaches the same commands.
RANK_WORDS = (r"rank\w*|outrank\w*|seo|posicion\w*|clasific\w*|classement|r[eé]f[eé]rencement|ranking|platzierung|"
              r"posizion\w*|ranqueamento|ranquear|\u0440\u0435\u0439\u0442\u0438\u043d\u0433|\u6392\u540d|\u30e9\u30f3\u30ad\u30f3\u30b0|\u0930\u0948\u0902\u0915|\u062a\u0631\u062a\u064a\u0628")
ASSISTANTS = r"chat ?gpt|claude|perplexity|gemini|copilot|ai answers?|ai assistants?|answer engines?|generative engines?|llms?|geo"
CMD_RULES = [
    (rf"({RANK_WORDS}).*\b(google|bing|search|{ASSISTANTS})\b|\b(google|bing|{ASSISTANTS})\b.*({RANK_WORDS})|keyword (research|gap)|competitor keywords?|content gap|outrank", ["/ofa-seo-gap"]),
    (rf"\b({ASSISTANTS})\b.*\b(answers?|cite\w*|citation\w*|mention\w*|visib\w*|appear\w*|show up|recommend\w*)\b"
     rf"|({RANK_WORDS}|cite\w*|visib\w*|appear\w*|show(?:s|ing)? up|apare[cz]\w*|appara\w*|erschein\w*).*\b({ASSISTANTS})\b|\b(generative engine optimi[sz]ation|ai visibility|llms\.txt)\b", ["/ofa-geo"]),
    (rf"\b(ai overviews?|ai mode|aio)\b|({RANK_WORDS}).*\bgoogle\b|\bgoogle\b.*({RANK_WORDS})", ["/ofa-aio"]),
    (r"\b(featured snippets?|people also ask|voice search|answer[- ]first|aeo|faq schema)\b", ["/ofa-aeo"]),
    (r"\b(technical seo|seo audit|sitemap|robots\.?txt|hreflang|canonical|structured data|schema markup|core web vitals)\b", ["/ofa-seo"]),
    (r"\b(branch audit|pre[- ]?push|before (i |we )?push(ing)?|ready to (push|merge)|audit (my|the|this|our) (branch|code|codebase|repo\w*|project|changes)|code audit)\b", ["/ofa-audit"]),
    (r"\b(deep[- ]?dive audit|audit deep|project[- ]wide audit)\b", ["/ofa-audit deep"]),
    (r"\b(finish (the |this |my )?branch|wrap up (the |this )?branch|merge or discard|done with (the |this )?branch)\b", ["/ofa-finish"]),
    (r"\b(grill (me|my|this|the)|stress[- ]test (my|the|this) (plan|idea|design)|poke holes|interview me)\b", ["/ofa-grill"]),
    (r"\b(pre[- ]?launch|before (i |we )?launch|go live|launch checklist|launch(ing)? (next|this|tomorrow))\b", ["/ofa-prelaunch"]),
]


def suggest_commands(text):
    out = []
    for rx, cmds in CMD_RULES:
        if re.search(rx, text, re.I):
            out += [c for c in cmds if c not in out]
    return out


def detect_scope(text, mode):
    if mode == "HACKATHON":
        return "PIPELINE"
    if mode in ("BUILD", "GUIDE") and PRODUCT_RX.search(text) and (WHOLE_RX.search(text) or MAKE_PRODUCT_RX.search(text)):
        return "PIPELINE"
    return "PIECE"


def ref_files(spec):
    """Expand a fallback string like 'agents/x.md + 41' or 'references/domains/a.md + b.md' into real paths."""
    base = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
    out, last_dir = [], "references"
    for tok in re.findall(r"[\w./-]+\.md|\b\d{2}\b", spec):
        if tok.isdigit():
            out += sorted(os.path.relpath(p, base).replace(os.sep, "/") for p in glob.glob(os.path.join(base, "references", f"{tok}-*.md")))
        elif "/" in tok:
            out.append(tok)
            last_dir = os.path.dirname(tok)
        else:
            out.append(f"{last_dir}/{tok}")
    return [p for p in dict.fromkeys(out) if os.path.isfile(os.path.join(base, p))]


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
    for cmd, sid in (("/ofa-seo-gap", "seo-gap"), ("/ofa-geo", "seo-playbook"), ("/ofa-aio", "seo-playbook"),
                     ("/ofa-aeo", "seo-playbook"), ("/ofa-seo", "seo-playbook"), ("/ofa-audit", "audit"),
                     ("/ofa-audit deep", "audit"), ("/ofa-finish", "git-workflow"), ("/ofa-grill", "grill-me")):
        if cmd in suggest_commands(text) and sid not in picked:  # multilingual command rules reach the specialist too
            picked[sid], why[sid] = THRESHOLD, f"command match: {cmd}"

    # --- always-on rules (the 'never miss' guarantees) ---
    if incident:
        picked["security-master"] = 99
        why["security-master"] = "incident: contain, preserve evidence, rotate secrets (runs alone first)"
        for extra, reason in (("devops-master", "restore from clean backup, rotate deploy keys, redeploy"),
                              ("legal-compliance", "breach notification duties per jurisdiction (e.g. GDPR 72h, CERT-In 6h, state breach laws)")):
            picked.setdefault(extra, 50)
            why.setdefault(extra, reason)
    elif mode == "HARDEN":
        picked["security-master"] = max(picked.get("security-master", 0), 99)
        why["security-master"] = "hardening lead: threat model, headers/CSP, authz, rate limits, secrets, dependency audit"
        for extra, reason in (("backend-data-master", "rate limiting, authz on every route, validation, idempotency, safe errors"),
                              ("devops-master", "WAF/CDN rules, TLS/HSTS, secrets, backups, monitoring/alerts, rollback"),
                              ("qa-perf-a11y-master", "security regression tests + proof the hardening did not break devices/a11y/perf")):
            picked.setdefault(extra, 50)
            why.setdefault(extra, reason)
    elif mode in BUILDISH and (codey or any(s >= THRESHOLD for s, _ in sc.values())):
        if "security-master" not in picked:
            picked["security-master"] = 1
            why["security-master"] = "always-on: security threat-model before build + gate before ship"
        if mode in {"BUILD", "UPGRADE", "AUDIT", "HARDEN", "HACKATHON"} and codey and "qa-perf-a11y-master" not in picked:
            picked["qa-perf-a11y-master"] = 1
            why["qa-perf-a11y-master"] = "always-on: verification gate (tests, a11y, performance)"
        if mode in {"BUILD", "UPGRADE", "HACKATHON"} and codey and "slop-guard" not in picked:
            picked["slop-guard"] = 1
            why["slop-guard"] = "always-on: anti-slop and reuse check after every write"
        if mode == "HACKATHON" and "test-swarm" not in picked:
            picked["test-swarm"] = 1
            why["test-swarm"] = "hackathon: quick 200-persona swarm before the demo"
    if "ecommerce-master" in picked:
        for dep, reason in (("backend-data-master", "ecommerce depends on API/DB design"),
                            ("legal-compliance", "store: consumer law, sales tax or VAT or GST, policy pages")):
            if dep not in picked:
                picked[dep] = 1
                why[dep] = "dependency: " + reason
    if stack in ("php", "wp") and "backend-data-master" in picked:
        why["backend-data-master"] += f"; stack={stack}"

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
    scope = detect_scope(text, mode)
    load = ["references/60-pipeline-and-hackathon.md"] if scope == "PIPELINE" else []
    for e in entries:
        # in PIECE scope an always-on guard contributes its agent checklist only, not its full domain reference
        light = scope == "PIECE" and e["why"].startswith("always-on")
        load += [f"agents/{e['id']}.md"] + ([] if light else ref_files(SPECIALISTS[e["id"]][2]))
    try:  # focused playbooks from the skill library (references none at session start, loads only these)
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import library
        lib = [h["path"] for h in library.search(text, top=3)]
    except (ImportError, OSError):
        lib = []
    load += lib[:2]
    return {
        "input": text, "mode": mode, "scope": scope, "library": lib, "commands": suggest_commands(text), "load": [f for f in dict.fromkeys(load) if os.path.isfile(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", f))],
        "incident": incident, "stack": stack,
        "specialists": [e["id"] for e in entries],
        "stages": stages,
        "rules": ["security-master first and again as gate (never skip)", "stages are sync points: merge reports before next stage",
                  "specialist wins on niche detail, one-for-all wins on cross-cutting gates",
                  "every specialist runs its own freshness gate before stating versions/laws/prices"],
    }


def render(p, explain=False):
    lines = [f"SCOPE: {p['scope']}" + ("  (run the staged pipeline: scripts/pipeline.py; load each stage's files when it starts)" if p["scope"] == "PIPELINE" else "  (load only the files below, nothing else)"),
             "LOAD: " + (", ".join(p["load"]) or "SKILL.md rules only"),
             *(["COMMANDS: " + ", then ".join(p["commands"])] if p.get("commands") else []),
             f"MODE: {p['mode']}" + ("  [INCIDENT - containment first]" if p["incident"] else "") + (f"  stack={p['stack']}" if p["stack"] else "")]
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
    valid_stacks = ("php", "laravel", "wp", "next", "static", "node", "python", "django", "go", "rust",
                    "java", "spring", "kotlin", "swift", "c", "cpp", "csharp", "dotnet", "flutter",
                    "rails", "ruby", "bash", "elixir", "phoenix", "embedded", "arduino", "esp32", "stm32",
                    "typescript", "react", "sql")
    if stack and stack not in valid_stacks:
        print("error: --stack must be one of " + "|".join(valid_stacks), file=sys.stderr)
        return 2
    p = plan(text, stack, installed)
    p["market"] = market or "auto"
    print(json.dumps(p, indent=2, ensure_ascii=False) if as_json else render(p, explain or True))
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")  # Windows pipes default to cp1252
    sys.exit(main(sys.argv[1:]))
