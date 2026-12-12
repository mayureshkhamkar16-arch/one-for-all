---
name: regex-vs-llm-extraction
description: Chooses between regex, parsers and LLMs for extracting structured fields from text, and builds a hybrid extractor with validation and evals.
category: data
triggers: [extract data, regex or llm, parse text, structured extraction, information extraction, entity extraction, invoice parsing, json extraction]
agents: [ai-engineering-master, model-router, tdd-loop]
---
# Regex vs LLM extraction

An extractor that uses deterministic rules where the format is regular and an LLM only where language varies, with every output validated.

## When to use
- Pulling fields (dates, amounts, ids, names, addresses) out of emails, documents or logs.
- An LLM extractor is too expensive or slow at your volume.
- A regex extractor keeps breaking on new formats.
- Deciding the approach for a new document type.

## Steps
1. Collect 50 to 200 real samples and label the expected fields. This labeled set is your eval for every approach.
2. Classify each field:
   - Fixed format with a checkable shape (email, IBAN, ISO date, order id, URL): regex or a dedicated parser.
   - Structured documents (JSON, CSV, HTML tables, PDFs with text layers): a real parser (`json`, `csv`, an HTML parser, a PDF text library). Never regex HTML or JSON.
   - Free text with varied phrasing ("the payment should go out next Friday"), or semantics (sentiment, intent, which party is the buyer): LLM.
3. Use libraries for hard formats instead of handwritten regex: phone numbers, dates in many locales, currency amounts with locale separators.
4. Write regexes defensively: anchor them, use named groups, avoid nested quantifiers that cause catastrophic backtracking, set input length limits, and unit test with positive and negative cases.
5. For LLM fields, give a JSON schema with required fields and enums, use the provider's structured output or strict tool schema features, and instruct the model to return null when a field is absent rather than guessing.
6. Ask the LLM for the source span (quoted text) of each value and check the quote appears in the input. Reject or flag values without a matching span.
7. Validate every output in code regardless of source: types, ranges, checksums (IBAN, card Luhn where relevant), date sanity, cross-field rules (total equals sum of lines).
8. Build the hybrid: deterministic pass first; send to the LLM only documents or fields the rules did not resolve; send validation failures to human review.
9. Measure per field: precision, recall, cost per document and latency for regex only, LLM only and hybrid. Pick per field, not globally.
10. Monitor in production: rule hit rate, LLM fallback rate, validation failure rate. A rise means formats changed.

## Checks (done when)
- Labeled sample set exists and per-field metrics are recorded for each approach.
- Every extracted value passes schema and business validation before use.
- LLM-extracted values carry a source span that is verified in code.
- Regexes have unit tests including adversarial long inputs.
- Fallback and failure rates are monitored.

## Pitfalls
- Using an LLM for fields a 10 character regex handles perfectly, multiplying cost and latency.
- Using regex on HTML, nested JSON or multilingual free text, which breaks constantly.
- Trusting LLM output without validation; models produce plausible but wrong numbers.
- Locale assumptions: `1.234,56` and `1,234.56` are the same amount in different regions; dates like `03/04` are ambiguous.
- Sending sensitive documents to an external LLM without checking data processing terms and redacting where required.
