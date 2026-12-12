---
name: localization-testing
description: Tests localized UIs with pseudo-locales, right-to-left layouts, locale formatting and text expansion to catch layout and logic bugs early.
category: frontend
triggers: [localization testing, pseudo locale, rtl testing, right to left, locale formatting, text expansion, l10n qa]
agents: [qa-jury, test-swarm, qa-perf-a11y-master]
---
# Localization Testing

You catch hard-coded strings, truncation, right-to-left breakage and wrong number, date and currency formats before translators or users do.

## When to use
- Before shipping a new language or market.
- After large UI changes in a localized app.
- Bug reports about cut-off text, mirrored icons, or wrong dates.
- Setting up l10n checks in CI.

## Steps
1. Add a pseudo-locale build that transforms source strings: accented characters, 30 to 40 percent expansion, and bracket markers, so "Save changes" renders as a bracketed, accented, padded string. Hard-coded strings show up as plain text without brackets.
2. Run the main journeys in the pseudo-locale and screenshot each screen; look for unbracketed text, clipped text and overflow.
3. Test a real right-to-left locale (Arabic or Hebrew):
   - Set `dir="rtl"` and `lang` on `<html>`.
   - Use CSS logical properties (`margin-inline-start`, `padding-inline-end`, `inset-inline-start`) instead of left and right.
   - Mirror directional icons (back arrows, progress) but not logos, media controls or numbers.
   - Check mixed-direction text such as product codes and emails, using `<bdi>` or `dir="auto"` where needed.
4. Verify formatting uses `Intl` APIs with the active locale, never manual string building:
   ```ts
   new Intl.NumberFormat(locale, { style: "currency", currency }).format(amount);
   new Intl.DateTimeFormat(locale, { dateStyle: "medium", timeZone }).format(date);
   ```
   Check decimal separators, digit grouping, currency placement, first day of week, and 12 versus 24 hour clocks.
5. Test plural rules in languages with several forms (Polish, Arabic, Russian) for 0, 1, 2, 5, 21 and 101.
6. Test long and short languages (German, Finnish for length; Chinese, Japanese for line breaking without spaces) and CJK font fallbacks.
7. Test input: names with diacritics and non-Latin scripts, addresses without postal codes, phone numbers in international format.
8. Automate: run e2e suites in pseudo-locale and one RTL locale in CI, with visual regression snapshots per locale.
9. Have native speakers review screenshots in context before launch.

## Checks (done when)
- Pseudo-locale run shows zero unbracketed strings on core journeys.
- RTL screens mirror correctly with no left or right physical CSS in changed components.
- All numbers, dates and currencies are produced by `Intl` with the active locale.
- Plural forms render correctly for test counts in at least one multi-form language.
- Visual regression baselines exist for source, pseudo and RTL locales.

## Pitfalls
- Fixed-width buttons and labels clip translated text; allow wrapping and flexible widths.
- Using the browser locale for currency conversion; locale controls format, not which currency applies.
- Mirroring every icon in RTL, including checkmarks and media play buttons, which should not flip.
- Testing only with translated strings late in the cycle; pseudo-localize from day one.
- Formatting dates on the server in its own timezone; pass the user's timezone or format on the client.
