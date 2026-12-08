---
name: seo-master
description: "Industry-standard SEO reference covering technical SEO (crawlability, Core Web Vitals, indexing), on-page SEO (meta tags, schema, content structure), international SEO (hreflang), and the newer AEO/GEO layer (AI search/answer engine optimization). Use whenever building, auditing, or launching any page/site/app that needs search visibility."
---

SEO Master - Technical, On-Page, International, and AI-Search Reference

Four layers, covered in the order they should be fixed - technical SEO gates
everything else (a site Google can't crawl doesn't rank regardless of content
quality), on-page SEO is the controllable content/HTML layer, international
SEO applies once multi-market/multi-language is in scope, and AEO/GEO is the
newest layer (AI Overviews, ChatGPT, Perplexity citing your content).

**Honesty note:** SEO "rules" get treated as more certain than they are.
Where current data is genuinely mixed or evolving (notably: schema markup's
actual effect on AI citations, covered in Part 4), this file says so rather
than repeating outdated received wisdom as fact.

---

## PART 1: TECHNICAL SEO (gates everything else)

If a page can't be crawled, rendered, and indexed, nothing else in this file
matters - content quality and backlinks are irrelevant to a page Google
never sees correctly. Fix this layer first, always.

### 1.1: Crawlability

- **robots.txt** - verify it isn't accidentally blocking pages that should
  be indexed. Check explicitly, don't assume the default is safe - a
  misconfigured `Disallow: /` from a staging-environment leftover is a
  common real-world cause of total de-indexing.
- **XML sitemap** (`sitemap.xml`) - list every indexable URL, submit via
  Google Search Console and Bing Webmaster Tools, keep it in sync with
  actual site structure (don't list noindex'd or redirected pages)
- **Internal linking** - no orphan pages (pages with zero internal links
  pointing to them - search engines struggle to find and prioritize these).
  Every important page should be reachable within a few clicks from the
  homepage.
- **Redirect chains** - fix multi-hop redirects (A→B→C) down to a single
  hop (A→C) - chains waste crawl budget and dilute link equity
- **Crawl budget** - matters mainly for larger sites (1,000+ pages); keep
  low-value pages (internal search results, faceted filter combinations,
  admin/internal tools) out of the crawlable/indexable set via
  `robots.txt` or `noindex` so crawl budget concentrates on pages that
  matter
- **AI crawler access** - review `robots.txt` for AI-specific user agents
  (GPTBot, PerplexityBot, Google-Extended, etc.) and make a deliberate
  choice to allow or block them, rather than leaving it to whatever the
  framework/CMS defaulted to. Blocking them trades away AI-search visibility
  (Part 4) for content-scraping control - a real tradeoff, not a free choice
  either direction.

### 1.2: Indexing hygiene

- **Self-referencing canonical tag on every indexable page** - even pages
  with no duplicate risk should canonical to themselves; prevents accidental
  clustering from tracking parameters, casing variations, or trailing slashes
- **One canonical per page** - templates/plugins/JS head-managers
  accidentally emitting two conflicting canonical tags is a common bug;
  verify only one exists in the rendered HTML
- **Canonical targets must resolve** - HTTP 200, not blocked by robots.txt,
  not `noindex`. Remember: canonical is a *hint*, not a directive - if
  internal links, sitemap entries, and canonical tags disagree with each
  other about a page's "real" URL, Google can and will ignore the declared
  canonical and pick its own.
- **Keep all signals consistent** - internal links, sitemap URLs,
  breadcrumbs, and canonical targets should all point to the same preferred
  URL for a given piece of content. Conflicting signals are a top cause of
  Google indexing the "wrong" version of a page.
- **Audit indexed-vs-intended mismatches** via Search Console: pages that
  should be indexed but aren't, pages that shouldn't be indexed but are, and
  canonical conflicts

### 1.3: Core Web Vitals (confirmed Google ranking signal)

| Metric | What it measures | Target | Common fixes |
|---|---|---|---|
| **LCP** (Largest Contentful Paint) | Time until main content is visible | < 2.5s | Optimize/preload hero images, `font-display: swap`, CDN, server response time < 600ms |
| **INP** (Interaction to Next Paint) | Responsiveness to clicks/taps/keypresses - **replaced FID in March 2024**, FID is now a legacy/dead metric | < 200ms | Code-split, defer non-critical JS, move heavy work to web workers, avoid layout-thrash in event handlers |
| **CLS** (Cumulative Layout Shift) | Visual stability - content jumping during load | < 0.1 | Explicit `width`/`height` on images/video, `aspect-ratio` in CSS, reserve space, avoid late-injected DOM above existing content |

- Use **field data (CrUX/real-user data)**, not just lab data (Lighthouse/
  PageSpeed Insights alone) - Google's ranking signal is based on real-world
  field data, and lab data can look fine while field data (affected by real
  device/network diversity) fails
- A "Poor" INP (>500ms) specifically indicates the main thread is blocked by
  heavy JavaScript - this directly connects to the performance discipline
  already covered in `design-master.md` (transform/opacity-only animations,
  avoiding layout-triggering properties)
- Client-side rendering (CSR) forces the crawler to execute JavaScript to
  see basic content (price, description, etc.) - resource-intensive and can
  delay indexing. **Server-side rendering (SSR) or static generation is
  strongly preferred** for anything content/SEO-critical - this is a direct
  argument for Next.js SSR/SSG over pure client-rendered React for
  public-facing, SEO-relevant pages.

### 1.4: Mobile-first (not optional, confirmed since 2023)

Google indexes and ranks based on the **mobile version** of a site, not
desktop - if mobile has less content, is slower, or has different/missing
structured data than desktop, rankings reflect the *mobile* experience.
Content parity is mandatory: no "tap to read more" that hides body content
from mobile users that desktop users see by default. This ties directly to
the `universal-device-checklist.md` responsive-design work - mobile
responsiveness is not just a UX concern, it is a direct SEO requirement.

### 1.5: Security as an SEO factor

HTTPS on all pages is table stakes - verify no mixed-content warnings
(HTTP resources loaded on an HTTPS page). This connects directly to
`security.md` (Part 5, HSTS) - the security header work already defined
there also satisfies this SEO requirement; there's no separate "SEO
security" task beyond confirming it's actually live in production.

---

## PART 2: ON-PAGE SEO

### 2.1: Title tags & meta descriptions

```html
<title>Primary Keyword - Secondary Context | Brand Name</title>
<meta name="description" content="Concise, compelling summary with the
  target keyword, under ~155-160 characters, written to earn the click - 
  not just describe the page.">
```
- Every page needs a **unique** title and meta description - duplicates
  across pages confuse both search engines and users comparing SERP results
- Title tag is a strong ranking signal; meta description is NOT a ranking
  signal directly but strongly affects click-through rate from the SERP
- Front-load the primary keyword/intent where it reads naturally - don't
  force awkward phrasing purely for keyword placement

### 2.2: Heading structure

- **One `<h1>` per page**, describing the page's main topic
- Logical hierarchy - `<h2>` for major sections, `<h3>` for subsections
  nested under them - don't skip levels or use heading tags for visual
  styling alone (that's what CSS is for; headings are a structural/semantic
  signal both for SEO and for screen-reader accessibility)

### 2.3: Open Graph & Twitter/X Card tags (social share appearance)

```html
<meta property="og:title" content="...">
<meta property="og:description" content="...">
<meta property="og:image" content="https://.../share-image.jpg">
<meta property="og:url" content="https://...">
<meta name="twitter:card" content="summary_large_image">
```
Controls how the page appears when shared on social platforms/messaging
apps - not a direct search ranking factor, but affects click-through and is
frequently missed, resulting in broken/blank share previews.

### 2.4: Images

- **`alt` text** on every meaningful image - describes the image for
  screen readers AND gives search engines textual context for image search;
  decorative images should have empty `alt=""` (not omitted entirely)
  rather than a forced, meaningless description
- Serve modern formats (**WebP**, AVIF) with compression - pairs directly
  with the WOFF2/font-loading performance discipline in `design-master.md`;
  images are usually the largest contributor to a poor LCP score
- Explicit `width`/`height` attributes (or `aspect-ratio` in CSS) - prevents
  layout shift (CLS) as images load

### 2.5: Content structure for readability AND extraction

- Short paragraphs, descriptive subheadings, use of lists/tables where the
  content is genuinely list-like or comparative - this serves human
  scanability, and incidentally also serves AI-answer extraction (Part 4)
  since well-structured content is easier for both humans and models to
  parse
- Semantic HTML (`<article>`, `<nav>`, `<main>`, `<section>`) over generic
  `<div>` soup - helps both accessibility tooling and search engines
  understand document structure

### 2.6: Internal linking (content-level, beyond the technical crawlability point in 1.1)

After publishing any new page, deliberately add contextual internal links
*from* a few genuinely related existing pages *to* it - don't rely solely on
automated "related content" widgets. This is a manual habit that matters
more than most internal-linking tooling, since editorial-context links
(a real sentence linking to a real related page) carry more relevance signal
than a generic "you might also like" block.

---

## PART 3: STRUCTURED DATA (Schema.org / JSON-LD)

### 3.1: Format

**JSON-LD only** for new implementations - a standalone `<script
type="application/ld+json">` block, separate from visible HTML, that scales
cleanly across any CMS/framework. Microdata and RDFa (schema embedded
directly in HTML tags) are considered obsolete for new builds - don't use
them for anything new, though don't necessarily rip out working legacy
Microdata either.

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Organization",
  "name": "Your Company",
  "url": "https://yoursite.com",
  "logo": "https://yoursite.com/logo.png",
  "sameAs": ["https://linkedin.com/company/...", "https://twitter.com/..."]
}
</script>
```

### 3.2: The five schema types that matter most

| Type | Use for | Notes |
|---|---|---|
| **Organization** | Every site - the entity foundation | Highest-leverage starting point; establishes the business as a known entity |
| **Article / BlogPosting** | Editorial/blog content | Headline, author, datePublished, image |
| **Product** | E-commerce product pages | Price, availability, reviews - directly relevant to storefronts |
| **LocalBusiness** | Any site with a physical location | Address, hours, geo-coordinates |
| **FAQPage** | Q&A-formatted content | See important caveat below - keep it, but don't over-invest in it for AI-visibility reasons specifically |

### 3.3: Honest, current caveat on schema markup and AI visibility (important - don't skip)

A widely-repeated claim is "add schema markup to get cited by AI search."
**Current verified data does not support this as strongly as commonly
claimed.** Specifically:
- Google's own May 2026 AI search guidance states structured data is **not
  required** for AI Overviews or AI Mode
- A May 2026 study found adding JSON-LD schema did **not measurably
  increase AI citations** for pages already visible in AI Overviews
- Google **deprecated FAQ rich results** (the visible SERP feature) on May
  7, 2026 - though FAQPage schema itself still has some internal use and
  doesn't hurt anything by remaining
- What correlates with AI citation is **content quality and structure**
  (clear Q&A-formatted content, well-organized headings, comprehensive
  coverage) - not the presence of markup describing that structure

**Practical implication:** implement schema markup for its *proven*
purposes - rich results/snippets in traditional Google search, and helping
search engines parse entity/product/business data correctly. Don't treat it
as an "AI SEO lever" that alone will drive AI citations - that's where the
current evidence stops. Prioritize actually well-structured, well-written
content (Part 4) over maximizing schema coverage as an AI-visibility
strategy specifically.

### 3.4: Validation

Always validate before shipping: Google's **Rich Results Test**, the
**Schema Markup Validator** at validator.schema.org, and the Enhancements
report in Google Search Console after deployment - catches missing required
properties, broken JSON syntax, and incorrect date formats before they
reach production.

---

## PART 4: AEO & GEO (Answer Engine / Generative Engine Optimization)

The newest layer - optimizing for AI Overviews, ChatGPT, Perplexity, and
similar systems that synthesize answers and selectively cite sources, rather
than just ranking blue links. This is now considered a required fifth
pillar alongside technical/on-page/off-page/content SEO, not an optional
extra - AI Overviews reportedly appear on a large share of Google queries,
and organic click-through drops substantially on queries where they appear.

### 4.1: Content formatting for extraction

- Write **direct, compact, quotable answer blocks** (roughly 40-60 words)
  near the start of sections that answer a specific question completely - 
  this is the format AI systems extract and cite most readily
- Genuine **Q&A-formatted sections** (a clear question as a subheading,
  followed by a complete, self-contained answer) - this is a content
  *format* choice, not primarily a schema-markup choice (see 3.3)
- Comprehensive topic coverage on a page beats thin content spread across
  many pages - AI systems favor sources that answer a question completely
  in one place

### 4.2: Freshness and recency

- Recency measurably affects AI citation likelihood - content updated
  within the last ~30 days has been observed to get substantially more AI
  citations than older content; pages not updated on at least a quarterly
  cadence are meaningfully more likely to lose AI citations over time
- Visibly date content ("Updated [Month Year]") on high-value pages - 
  this is a legible freshness signal to both users and AI crawlers
- Different AI systems weight recency differently - treat fast-moving/
  time-sensitive content as needing more frequent updates than evergreen
  reference content

### 4.3: Transparency and citability signals

- Clear authorship, real citations to sources within your own content, and
  visible data provenance build credibility signals that models appear to
  weight when deciding what to trust and reuse
- Charts, tables, and organized data presentation help models parse and
  accurately reuse information - same underlying principle as the semantic
  HTML/heading-structure guidance in Part 2

### 4.4: GEO vs AEO vs traditional SEO - how they relate

- **SEO** - ranking in traditional blue-link search results
- **AEO** (Answer Engine Optimization) - formatting content to appear in
  answer-first features (Google AI Overviews, Bing Copilot, Perplexity
  instant answers)
- **GEO** (Generative Engine Optimization) - the broader practice of
  structuring content so generative AI systems select and cite it as a
  source at all, across surfaces

These are not separate strategies competing for resources - they're layers
on the same foundation. Good technical SEO + genuinely well-structured,
comprehensive, current content serves all three simultaneously; there is no
credible shortcut that gets AI-citation visibility without the underlying
content actually being good and well-organized.

---

## PART 5: INTERNATIONAL SEO (relevant for export/multi-market sites)

Directly relevant for anything serving multiple countries/languages - e.g.
an export-facing storefront selling to Gulf/Asian buyers, where different
markets may need different language, currency, or region-specific content.

### 5.1: URL structure decision (make this once, early - expensive to change later)

| Structure | Example | Tradeoff |
|---|---|---|
| ccTLD | `example.de` | Strongest geo-targeting signal, but requires building separate domain authority per market from scratch |
| Subdirectory | `example.com/de/` | Consolidates all link equity under one domain - **the default recommendation for most businesses entering new markets**, including most mid-size export/e-commerce businesses |
| Subdomain | `de.example.com` | Middle ground, generally weaker consolidation than subdirectory |

Decide with the multi-year operational reality in mind - this is a structural
decision that's expensive to reverse once content and links accumulate
against it.

### 5.2: hreflang (the standard signal for language/region targeting)

```html
<link rel="alternate" hreflang="en-us" href="https://example.com/us/" />
<link rel="alternate" hreflang="en-gb" href="https://example.com/uk/" />
<link rel="alternate" hreflang="ar-ae" href="https://example.com/ae-ar/" />
<link rel="alternate" hreflang="x-default" href="https://example.com/" />
```
Three non-negotiable requirements - verified as the most common source of
real-world hreflang failures (a large majority of international sites have
hreflang errors that fragment their rankings):

1. **Reciprocity** - if page A declares an alternate pointing to page B,
   page B MUST declare an alternate pointing back to A. One-directional
   hreflang is silently ignored by Google.
2. **Self-reference** - every page in a cluster must include an hreflang
   entry pointing to itself, not just to the other language versions
3. **Valid codes** - correct ISO language + region codes (`en-us`, not
   `en-UK` - invalid/reversed codes are a common, silent failure)

Additional rules:
- **`x-default`** - a fallback hreflang value for users who don't match any
  declared language/region, typically pointing to a language-selector page
  or the primary/default market version
- Don't declare alternates to `noindex`'d, robots-blocked, or non-200 pages
 - this tells Google the page belongs in the international cluster while
  simultaneously preventing it from being indexed, a direct contradiction
- Hreflang is for **language/region only** - never use it to handle
  currency-only differences; use the same URL/page for pure price/currency
  variation without a real language difference
- For sites with many pages, centralize hreflang in the **XML sitemap**
  rather than per-page HTML `<head>` tags - operationally far easier to
  audit and bulk-update at scale, and is the standard recommendation for
  e-commerce/large sites specifically
- Hreflang and canonical tags must **agree** - a canonical pointing to a
  different language/country than what hreflang declares sends conflicting
  signals and commonly causes crawl-budget waste or Search Console errors
- **Verify, don't assume** - test actual served results using a VPN set to
  the target country, or via Search Console's international targeting
  reports, since incorrect implementation can be silently ignored rather
  than throwing a visible error

### 5.3: Geo-targeting caveats

- Automatic redirects based on IP address or `Accept-Language` header can
  actively harm both crawling (Googlebot may see a different, unintended
  variant depending on its crawl origin) and user experience (a real user
  temporarily traveling gets redirected to the wrong market's content).
  Prefer a visible language/region **switcher** the user controls, over
  silent automatic redirection.
- hreflang is a strong *hint*, not a guarantee - actual served results are
  also influenced by the user's own location, browser language settings,
  and search history; correct implementation improves the odds
  significantly but doesn't guarantee the "right" version always appears

---

## PART 6: SEO AUDIT CHECKLIST (run this, don't just read it - quarterly minimum)

### Blocking issues (fix first: these prevent any visibility at all)
- [ ] Site is not accidentally blocked via `robots.txt` or a stray `noindex`
- [ ] HTTPS working on all pages, no mixed-content warnings
- [ ] XML sitemap exists, is current, and is submitted to Search Console
- [ ] No orphan pages - every important page has internal links pointing to it

### Technical
- [ ] Core Web Vitals pass on real field data (CrUX), not just lab data - 
      LCP < 2.5s, INP < 200ms, CLS < 0.1
- [ ] Mobile version has full content parity with desktop
- [ ] Self-referencing canonical on every indexable page, targets return 200
- [ ] No redirect chains longer than one hop
- [ ] AI crawler access in `robots.txt` is a deliberate choice, not a default

### On-page
- [ ] Every page has a unique title tag and meta description
- [ ] One `<h1>` per page, logical heading hierarchy beneath it
- [ ] All meaningful images have descriptive `alt` text; decorative images
      have empty `alt=""`
- [ ] Open Graph/Twitter Card tags present and rendering correctly when shared
- [ ] Semantic HTML used for document structure, not generic `<div>` soup

### Structured data
- [ ] JSON-LD (not Microdata/RDFa) used for all new schema
- [ ] Organization schema present site-wide at minimum
- [ ] Relevant page-type schema present (Product/Article/LocalBusiness as
      applicable)
- [ ] All schema validated via Rich Results Test before shipping

### AEO/GEO
- [ ] High-value pages have clear, extractable, comprehensive answer
      content - not just schema markup standing in for actual content quality
- [ ] Content freshness dates visible and genuinely current on high-value pages
- [ ] Q&A-formatted sections used where the content is genuinely question-shaped

### International (if applicable)
- [ ] hreflang reciprocal, self-referencing, valid codes
- [ ] hreflang and canonical tags agree with each other
- [ ] No alternates declared to noindex/blocked/non-200 pages
- [ ] Verified with an actual geo-targeted test (VPN or Search Console
      international report), not just assumed correct from the code

---

## Verification discipline

SEO guidance shifts genuinely fast - Core Web Vitals thresholds have moved
before (FID→INP in March 2024) and will again, Google's own AI-search
guidance is actively evolving (the May 2026 schema/AI-citation finding in
Part 3.3 is a recent, significant update to previously-common advice), and
algorithm updates can shift best practices without much warning. Before
treating any specific number or claim here as permanent, especially in Parts
3-4 (structured data and AI search - the fastest-moving areas covered),
verify against Google Search Central's current documentation and recent
Search Engine Journal/industry reporting rather than assuming this file's
snapshot stays accurate indefinitely. The underlying principles (crawlability
gates everything, content quality drives citation, hreflang needs
reciprocity) are stable; specific thresholds and AI-search mechanics are the
part most likely to need a refresh.