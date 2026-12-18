# 68: Search visibility suite (SEO, AEO, GEO, AIO)

Loaded on demand by `/ofa-seo`, `/ofa-aeo`, `/ofa-geo`, `/ofa-aio` and the G6 sub-gates. Extends `seo-playbook` and `seo-gap`; it does not replace them. Region-neutral: every place, language, currency and law is a parameter (`{{place}}`, `{{lang}}`, `{{currency}}`, `{{jurisdiction}}`).

as_of: 2026-12-18. Grades: A official doc from the engine or crawler owner; A* official source confirmed through a search snippet of that URL, page not read in full (re-read before quoting wording); B measured study with a published method; C practitioner view; X myth or contradicted by official docs; UNVERIFIED not confirmed. Search behaviour changes often: re-check any A* row older than 90 days with `references/26-live-research.md` before relying on it.

## 1. One rule above all

Classic results and AI answers on the large engines draw from the same index. A page that is crawlable, indexable and eligible for a snippet is the entry ticket for SEO, AEO, GEO and AIO alike (A*, developers.google.com/search/docs/appearance/ai-features; bing.com/webmasters/help/webmaster-guidelines-30fba23a). Fix crawl and index first; everything else is secondary.

## 2. SEO

| Area | Do | Grade |
|---|---|---|
| Technical | 200 status on canonical URLs, one canonical per page, XML sitemap, robots.txt that blocks no CSS or JS, no soft 404s, redirects in one hop, HTTPS, fast LCP and INP on a mid-range phone | A* (Search Central fundamentals) |
| On-page | one H1 matching intent, descriptive title and meta description, internal links with descriptive anchors, people-first content (who wrote it, how, why) | A* creating-helpful-content |
| Structured data | only types still shown (check the live Search gallery); valid JSON-LD that matches visible content; unused markup may stay | A* search-gallery; 2023 HowTo/FAQ post |
| E-commerce | Product, Offer, review data matching the page; stable product URLs; out-of-stock pages kept with status, not 404 | A* (product structured data docs) |
| B2B and export | one page per product line and per {{lang}} market, spec tables as HTML text, downloadable sheets linked not replacing text, RFQ path with no forced sign-in | C |
| International | hreflang (link tags, HTTP headers or sitemap), reciprocal, with x-default; also `lang` on html and Content-Language for engines that weigh those | A* localized-versions; Bing position UNVERIFIED |
| Local | Business profile with the real name and real address in {{place}}, one profile per location, hours kept true; LocalBusiness markup matching it; same name, address and phone everywhere | A* business profile guidelines |
| Migration | URL map old to new, 301 each, keep content parity, move sitemaps, watch index coverage for 8 weeks | C |
| Traffic drop | separate measurement change, seasonality, a manual action, a core update, a technical break (robots, noindex, canonical, status codes) before touching content | C |
| AI-written content | allowed; mass pages made to manipulate rankings are scaled content abuse; disclose automation where readers would ask; never invent authors | A* spam policies, using-gen-ai-content |

## 3. AEO: answer engines, snippets, voice

- Featured snippets are picked automatically; there is no markup to request one (A*). Write a question as a heading, answer it in the first 40 to 60 words under it, then the detail (C).
- Question-led pages: real questions from support tickets, search console queries and sales calls; one question per heading (C).
- Schema reality check (2026-12-18): HowTo rich results ended in 2023; FAQ rich results stopped for all sites on 2026-05-07 and the docs were removed on 2026-06-15 (A*, developers.google.com/search/updates). "FAQ or HowTo schema wins voice answers or People Also Ask" is X. Speakable is beta with narrow availability (A*). People Also Ask has no official lever (UNVERIFIED).
- Keep FAQ blocks for users and for engines that read page text; do not sell the markup as a ranking lever.

## 4. GEO: generative engines (chat assistants, answer engines)

- Citation-worthy claims: a number, its source link, the date. Quotations, statistics and cited sources raised visibility in generated answers by up to about 40 percent in one lab benchmark (B, arxiv.org/abs/2311.09735; effect varies by domain).
- Entity clarity: one name for the brand or product, an About page with facts (founded, people, what it does, where it serves), Organization markup with `sameAs` links, the same facts on every profile the brand controls (C).
- Never hide instructions for language models in pages: Bing treats it as manipulation and can delist (A*, Bing guidelines 2026-02-27).
- Crawler access policy: decide per purpose. Training (T), search and answer citation (S) and user-triggered fetch (U) are separate tokens; blocking T does not remove a site from S answers.

| Owner | Token | Purpose | robots.txt | Grade |
|---|---|---|---|---|
| Google | Googlebot | S, includes AI Overviews and AI Mode | yes | A* |
| Google | Google-Extended | T and grounding in Gemini apps; not Search, not AI Overviews | yes | A* |
| OpenAI | GPTBot | T | yes | A* |
| OpenAI | OAI-SearchBot | S | yes | A* |
| OpenAI | ChatGPT-User | U | may not apply | A* |
| Anthropic | ClaudeBot | T | yes | A* |
| Anthropic | Claude-SearchBot | S | yes | A* |
| Anthropic | Claude-User | U | yes | A* |
| Perplexity | PerplexityBot | S | yes | A* |
| Perplexity | Perplexity-User | U | generally no | A* |
| Apple | Applebot / Applebot-Extended | S / T | yes | A* |
| Microsoft | bingbot | S, includes Copilot grounding | yes | A* |
| Common Crawl | CCBot | open dataset others train and index on | yes | A* |
| Meta | meta-externalagent | T and indexing | token listed; compliance UNVERIFIED | A* / UNVERIFIED |

User-agent strings can be spoofed: verify with the owner's published IP ranges or reverse DNS before trusting logs. A shared training opt-out token in robots.txt (`__usage_ai-training`, IETF individual draft) was announced by Google for 2027 (A*, Google Search Central blog 2026-10-30); support by others is C.

- llms.txt: a proposal (llmstxt.org, 2024). Google says it is not needed for AI Overviews or AI Mode and neither helps nor harms (A*). No other major engine has said officially that it reads it (UNVERIFIED). Optional, low cost, never a promised lever (X for ranking).

## 5. AIO: Google AI Overviews and AI Mode

- Eligibility: indexed and snippet-eligible; no special markup, no AI text file, no chunking or rewriting needed (A*, ai-features; AI optimization guide 2026-05-15).
- Controls: `nosnippet` keeps content out as a direct input; `max-snippet` limits it; both also shrink the classic snippet (A*). Whether `data-nosnippet` sections are excluded from AI inputs is UNVERIFIED. A Search Console site-level opt-out of generative features exists (rolled out by 2026-08-31, A*); opting out means no traffic from those features.
- Google-Extended does not control AI Overviews (A*); "block Google-Extended to leave AI Overviews" is X.
- Measurement limits: AI Overview and AI Mode clicks and impressions are counted inside the Performance report search type "Web"; the generative AI report is a filtered view of the same data, so never add the two; AI Overviews and AI Mode cannot be split from each other (A*). Bing Webmaster Tools has an AI Performance report in preview (A*).

## 6. AI visibility check (repeatable)

Use `templates/ai-visibility-prompts.md`: a fixed set of prompts per intent (category, comparison, problem, brand, local in `{{place}}`), run on each assistant the brand cares about, three runs per prompt per assistant, logged with date, assistant, model shown, cited or not, URL cited, position, and a verbatim excerpt. Report the citation rate per intent, never one lucky answer. Re-run on the same prompts after each change; compare rates, not single replies. Answers vary by account, location and time: state that limit in every report.

## 7. Release gate G6 (sub-gates)

| Gate | Pass when |
|---|---|
| G6a technical SEO | every indexable page returns 200 with one self canonical; sitemap lists only those; robots.txt allows assets; title, meta description, one H1 per page; no broken internal links; hreflang reciprocal with x-default when there is more than one {{lang}} |
| G6b schema | JSON-LD parses, uses only types in the live Search gallery, matches visible content, Organization (and LocalBusiness or Product where they apply) present; no FAQ or HowTo markup promised as a rich result |
| G6c AEO | each key page answers its main question in the first 60 words under a question heading; questions come from real data (search console, support, sales) |
| G6d GEO and AIO | pages snippet-eligible (no accidental nosnippet or noindex); crawler policy written per token (T, S, U) and robots.txt matches it; claims carry source links and dates; entity facts consistent; no hidden instructions to models; AI visibility baseline recorded (section 6) |

A gate that cannot be checked yet (no live URL, no search console access) is reported as NOT RUN with the reason, never as pass.
