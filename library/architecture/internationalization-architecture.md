---
name: internationalization-architecture
description: Builds i18n into an app with locale negotiation, ICU messages, CLDR formatting, time zones and translation workflow; use before adding languages or regions.
category: architecture
triggers: [i18n, internationalization, localization, translations, locale, multi language, icu message format, time zones, rtl]
agents: [design-master, docs-master, qa-perf-a11y-master]
---
# Architect internationalisation

Any language, script, region and time zone can be added by translators and configuration, not code changes, and dates, numbers, currencies and plurals render correctly everywhere.

## When to use
- Launching in a second language or region.
- Strings are hard-coded or concatenated in UI and emails.
- Dates, currencies or plurals display wrongly for some users.
- Supporting right-to-left scripts such as Arabic or Hebrew.

## Steps
1. Identify locales with BCP 47 tags (`en`, `fr-CA`, `pt-BR`, `ar`, `zh-Hant`). Separate language (UI text) from region settings (currency, formats) and from time zone; store each on the user profile.
2. Locale negotiation order: explicit user choice, then account setting, then `Accept-Language`, then a default. Use a fallback chain (`fr-CA` to `fr` to default). Put the locale in the URL path for public, indexable pages (`/fr-ca/...`) and add `hreflang` links.
3. Externalise all user-facing text into message catalogues keyed by stable ids (`checkout.total.label`), never by English text.
4. Use ICU MessageFormat for variables, plurals and gender, never string concatenation:
   ```text
   cart.items = {count, plural, =0 {Your cart is empty} one {# item} other {# items}}
   ```
5. Format with CLDR-backed APIs, not hand-made patterns: `Intl.NumberFormat`, `Intl.DateTimeFormat`, `Intl.PluralRules` in JS, or ICU or Babel libraries server-side.
6. Store timestamps in UTC; convert to the user's IANA time zone (`Europe/Berlin`, `Asia/Kolkata`) only for display. Store local-only dates (birthdays) as plain dates.
7. Money: integer minor units plus ISO 4217 code; minor-unit digits vary (JPY 0, USD 2, KWD 3). Format with the currency formatter for the locale.
8. Layout: support text expansion of 30 to 40 percent; use CSS logical properties (`margin-inline-start`) and `dir="rtl"` for RTL locales; mirror directional icons.
9. Text handling: UTF-8 everywhere, locale-aware sorting (`Intl.Collator` or database collations), and Unicode-aware validation for names and addresses (no ASCII-only regexes).
10. Translation workflow: extract keys automatically, give translators context and screenshots, and sync with a translation management system through files or its API. Fail CI on missing keys for shipped locales or fall back visibly in non-production.
11. Test with a pseudo-locale (accented, lengthened text) to find hard-coded strings and truncation.

## Checks (done when)
- No user-facing string is hard-coded; the pseudo-locale run shows none.
- Plurals render correctly for languages with several plural forms (for example Polish, Arabic).
- Dates, numbers and currencies use locale formatters and stored UTC times.
- An RTL locale renders with mirrored layout and no overlap.
- CI flags missing translations for shipped locales.

## Pitfalls
- Concatenating sentence fragments: word order differs by language. Use full messages with placeholders.
- Using flags to represent languages: languages are not countries. Use language names.
- Assuming two decimal places for every currency: use the ISO 4217 minor unit.
- Detecting locale from IP only: respect user choice and browser settings first.
- Translating keys inside code reviews by developers: use a proper translation workflow with reviewers.
