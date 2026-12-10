# Translation checklist (reference, not an agent)

Use before shipping a new locale. Not a substitute for a native reviewer; this is the first pass so the native reviewer's time is spent on taste, not formatting.

## Hard requirements per locale

- [ ] Date format matches locale (DD/MM/YYYY for IN/UK/EU, MM/DD/YYYY for US, YYYY-MM-DD for JP/ISO).
- [ ] Number separators (1,000.00 vs 1.000,00) match locale.
- [ ] Currency symbol position (Rs. 100 vs 100 EUR vs $100) matches locale.
- [ ] Phone format matches locale (+91 for IN, +1 for US).
- [ ] Address format matches locale (postcode position, state optional).
- [ ] Name order (family-first in JP/KR/CN; given-first in EN/ES/PT).
- [ ] Honorifics / formality level: formal vs informal you (Hindi); tu / usted (Spanish); keigo (Japanese); vous (French); senhor (PT).
- [ ] Legal copy compliance (GDPR for EU; DPDP for IN; LGPD for BR; PIPEDA for CA). Open a legal-jury review.
- [ ] RTL mirroring where relevant (ar, he, fa): icons, progress bars, breadcrumbs, scroll direction.
- [ ] Currency conversion shown for prices.
- [ ] Untranslatables (brand name, technical terms) stay as-is.
- [ ] No English idioms that translate literally ("under the hood" -> "car engine" in direct translation).
- [ ] Line breaks fit mobile (Japanese: short lines; German: anticipate 30-40% longer text vs English).

## Soft (taste) checks

- [ ] CTA uses action verbs in that language (not a noun).
- [ ] Error messages are short, actionable, polite (tone varies by locale: direct in DE/NL, softer in JP/UK).
- [ ] Marketing copy carries the brand voice through the translation (not a literal flip).
- [ ] Any dialect choice named and consistent (LATAM Spanish vs Iberian; BR Portuguese vs PT Portuguese; Mandarin simplified vs traditional; Hindi Devanagari vs Latin / Hinglish for urban consumer).

## Workflow

1. Machine-translate the source -> target.
2. Run this checklist on the output.
3. Send to a native reviewer with any items this checklist flagged.
4. Ship when native reviewer signs off.

## When to open a legal-jury

Any time the translated locale is a market with its own legal regime (EU, UK, India, Brazil, Canada, Japan, Australia, Singapore, UAE). See `/ofa-legal-jury`.
