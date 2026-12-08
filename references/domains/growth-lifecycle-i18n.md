# Growth, conversion, email lifecycle and localization

## 1. Measurement foundation
- One event taxonomy (object_action names, required properties, owner). Document it. Track only what a decision needs.
- Consent first: no non-essential analytics or ad tags before consent where the market requires it. Server-side events must respect the same consent state.
- Core funnel metrics per product type: acquisition, activation, conversion, retention, revenue per user, support load. Define each metric once.

## 2. Conversion work
1. Find the leak with data and session evidence before changing design: funnel drop-offs by device, source and step.
2. Hypothesis format: "Because we saw X, changing Y will improve Z for segment S, measured by M."
3. Experiments: set minimum detectable effect and sample size before launch, run full weeks, no peeking at significance, one primary metric plus guardrails (speed, errors, refunds). With low traffic use qualitative research and sequential or Bayesian methods rather than underpowered tests.
4. Checklist: speed on mobile, clear value proposition, trust signals, fewer form fields, guest checkout, payment options for the market, delivery and return clarity, error messages that help, accessible forms.

## 3. Email and messaging lifecycle
- Separate transactional from marketing streams and domains or subdomains.
- Flows: welcome, activation, abandoned cart or incomplete setup, post-purchase and review request, replenishment, winback, sunset. Each flow has a goal metric, a stop rule and frequency caps.
- Deliverability: SPF, DKIM, DMARC aligned; one-click unsubscribe headers and visible unsubscribe link; low complaint rate; warm up new domains; clean lists. VERIFIED 2026-11-25 (Google Workspace Admin Help, support.google.com/a/answer/14229414, and sender guidance summaries): Gmail and Yahoo treat senders of about 5,000 or more messages per day as bulk senders; SPF and DKIM are required for all senders, bulk senders also need DMARC with at least p=none and aligned From domain; marketing mail needs one-click unsubscribe per RFC 8058; keep user-reported spam rate below 0.3 percent (aim for under 0.1); transactional mail is exempt from one-click unsubscribe. Re-check before launches.
- Consent per channel and market (email, SMS, push, WhatsApp). Store proof of consent with timestamp, source and notice version. Honor opt-outs fast.
- Content: plain-text alternative, dark-mode safe, accessible, no misleading subject lines, no fake urgency.

## 4. Localization workflow
- i18n first: externalized strings with ICU message format, plural and gender rules, no string concatenation, no text in images, stable keys.
- Locale handling: route by path or domain with hreflang pairs, locale-aware formats via Intl, store UTC, user-selectable language, remembered choice.
- Layout: expect 30 to 40 percent text growth, logical CSS properties for right-to-left, fonts with script coverage, line-height tuned per script.
- Translation pipeline: source strings in git, a translation management system or files, glossary and style guide, context screenshots, pseudo-localization in CI, machine translation with human review for marketing, legal and medical text.
- QA: per-locale screenshots, truncated text checks, sorting and search behavior, address and phone formats, currency and tax display, SEO tags per language.
