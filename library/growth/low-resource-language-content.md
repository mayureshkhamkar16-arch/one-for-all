---
name: low-resource-language-content
description: Creates and localizes content in low-resource languages with native review, correct scripts, fonts and search setup; use when reaching underserved speakers.
category: growth
triggers: [low resource language, localization, minority language, translate content, multilingual site, local language content, hreflang, transliteration, native speaker review]
agents: [growth-master, seo-playbook, language-reviewer]
---
# Content in low-resource languages

Publishes useful, natural content in languages with little digital text or weak machine translation, so speakers can find, read and trust it.

## When to use
- Reaching audiences whose main language is poorly served online.
- Machine translation output reads wrong to native speakers.
- Launching a product in regions with many local languages.
- Building support content or onboarding for non-dominant language speakers.

## Steps
1. Choose languages from evidence: user locale data, support requests, search demand, and partner input. Note dialects, scripts in use (some languages use more than one) and whether speakers prefer the native script or a romanized form online.
2. Recruit at least two native speakers per language: one translator or writer, one independent reviewer from the target region. Pay them fairly and credit them if they wish.
3. Write source content for translation: short sentences, no idioms or puns, no text inside images, and a glossary of product terms with notes on which to keep in the original language.
4. Build a terminology list with the reviewers: approved terms, forbidden terms, formality level, and how to handle borrowed words.
5. Translate with transcreation where needed: adapt examples, names, currencies, units, date formats and cultural references, not just words. Machine translation can draft, but a native speaker must edit every line.
6. Technical setup:
   - Store and serve UTF-8 and normalize text to Unicode NFC before saving and comparing.
   - Use fonts that cover the script (for example the Noto family) and test rendering of combining marks and ligatures.
   - Set `lang` with correct BCP 47 tags (for example `<html lang="yo">`), and `dir="rtl"` for right-to-left scripts.
   - Add `hreflang` links between language versions with an `x-default`.
   - Use translated slugs only if users type and share them that way.
7. Search: research what speakers actually type, which may mix languages or use romanization; include those variants naturally.
8. Review in context: native reviewers check pages on real devices, including low-end phones and slow networks common in the region.
9. Collect feedback with a visible "report a translation problem" link and fix reports quickly.
10. Keep versions in sync: track source updates and flag translated pages that are out of date.

## Checks (done when)
- Each language has a glossary and two native-speaker sign-offs.
- Text renders correctly on common devices in the region with the chosen fonts.
- `lang`, `dir` and `hreflang` attributes are present and valid.
- No user-facing machine translation is published without native edit.
- Out-of-date translations are flagged automatically when the source changes.

## Pitfalls
- Publishing raw machine translation; errors in low-resource languages are frequent and erode trust.
- Picking one dialect or script without asking the audience which they use.
- Text baked into images cannot be translated or read by screen readers.
- Missing glyph support shows empty boxes; test fonts on real devices.
- Treating translators as a one-off cost; content drifts out of sync without an owner.
