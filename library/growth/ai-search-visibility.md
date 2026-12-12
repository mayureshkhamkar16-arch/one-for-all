---
name: ai-search-visibility
description: Improves how a brand is found, cited and described by AI assistants and AI search answers; use when AI tools ignore or misstate your product.
category: growth
triggers: [ai search, ai visibility, generative engine optimization, geo, aeo, chatgpt citations, ai overviews, perplexity, llm visibility, ai crawlers]
agents: [seo-playbook, growth-master, source-verifier]
---
# Visibility in AI search and assistants

Makes a brand easy for AI assistants and AI search features to crawl, understand and cite accurately, and tracks how often it appears.

## When to use
- Prospects say they found competitors through an AI assistant but not you.
- AI answers describe your product, pricing or features wrongly.
- You need a baseline of how often the brand is cited for category questions.
- You are deciding which AI crawlers to allow or block.

## Steps
1. Build a prompt set of 30 to 100 real questions buyers ask: category ("best tools for X"), comparison ("A vs B"), problem ("how do I fix Y"), and brand ("is <brand> good for Z"). Take wording from sales calls and support tickets.
2. Baseline: run each prompt in the assistants your audience uses, in a clean session, and record: mentioned (yes or no), position, sentiment, cited URLs, factual errors. Repeat monthly; answers vary, so run each prompt at least 3 times.
3. Crawler access: decide per bot in `robots.txt`. Vendors publish separate user agents for training and for search or live retrieval (for example `GPTBot` and `OAI-SearchBot`, `ClaudeBot`, `PerplexityBot`, and the `Google-Extended` token). Check each vendor's current docs for names and meaning before editing. Blocking retrieval bots removes you from their answers.
4. Make pages easy to quote:
   - Lead each section with a direct 1 to 3 sentence answer, then detail.
   - Use clear headings phrased like questions people ask.
   - Put key facts (pricing, limits, supported platforms, integrations) in plain HTML text and tables, not only images or scripts.
   - Keep one canonical, up-to-date page per fact so sources do not conflict.
5. Add structured data matching visible content: Organization (with `sameAs` links to official profiles), Product or SoftwareApplication, Article with author, FAQPage where a real FAQ exists.
6. Publish citable assets: original data, benchmarks, glossaries, comparison pages that are honest about trade-offs, and documentation that is publicly crawlable.
7. Strengthen third-party presence: accurate listings on review sites, directories and marketplaces; mentions in reputable publications; active answers in communities where your category is discussed. Assistants often cite these over your own site.
8. Fix errors at the source: update the outdated pages assistants cite, correct third-party listings, and publish a clear page stating current facts.
9. Optionally publish an `llms.txt` file summarizing key pages; treat it as an unconfirmed convention, not a ranking lever.
10. Track referrals from AI assistants in analytics by referrer domain and compare against the monthly prompt baseline.

## Checks (done when)
- A documented prompt set and baseline sheet exist with at least one repeat run.
- `robots.txt` reflects a deliberate allow or block decision for each AI crawler.
- Key facts are in crawlable text on one canonical page each.
- Organization and product structured data validate.
- Known factual errors in AI answers have a corrected source page.

## Pitfalls
- Blocking all AI bots out of habit and then wondering why answers omit you. Separate training from retrieval decisions.
- Trusting one run of one prompt; answers are probabilistic, so sample repeatedly.
- Hiding facts in PDFs, images or client-only rendering that crawlers skip.
- Keyword-stuffed or fake reviews to game answers can backfire and breach platform rules.
- Expecting instant change; model and index updates lag, so measure over months.
