---
name: literature-review
description: Conducts a structured literature review with a protocol, reproducible searches, screening, data extraction, quality appraisal and a transparent synthesis.
category: data
triggers: [literature review, systematic review, prisma, scoping review, research synthesis, related work, evidence review, screening papers]
agents: [research-streams, source-verifier, docs-master]
---
# Structured literature review

A review whose question, searches, inclusion decisions and synthesis are documented well enough that someone else could repeat it.

## When to use
- Writing related work for a paper, thesis or grant.
- Summarizing evidence before a product, policy or research decision.
- Running a systematic or scoping review.
- Checking what is already known before starting a study.

## Steps
1. Choose the review type: narrative (quick overview), scoping (map what exists), or systematic (answer a focused question with explicit methods). Systematic reviews in health often follow PRISMA 2020 reporting and may be registered (for example in PROSPERO).
2. Write a protocol: question (for clinical topics, a PICO frame: population, intervention, comparison, outcome), inclusion and exclusion criteria (study type, years, languages, population), sources, and planned synthesis.
3. Search at least two relevant databases (for example PubMed, Scopus or Web of Science, OpenAlex, discipline databases) plus grey literature where relevant. Record each query, database and date.
4. Export all results to a reference manager or screening tool, deduplicate by DOI and normalized title, and record counts at each stage.
5. Screen titles and abstracts against criteria, then full texts. For systematic reviews, two reviewers screen independently and resolve conflicts; record exclusion reasons for full texts.
6. Use citation chasing: check references of included papers and papers that cite them.
7. Extract data into a fixed form: study design, setting, sample size, population, measures, results with effect sizes and uncertainty, funding and conflicts.
8. Appraise quality and risk of bias with a tool that fits the study design (for example RoB 2 for randomized trials, ROBINS-I for non-randomized studies, CASP checklists).
9. Synthesize: group by theme or outcome; use meta-analysis only when studies are similar enough and you have the statistical expertise; otherwise give a structured narrative. State the certainty of evidence.
10. Report with a flow diagram (records found, screened, excluded with reasons, included), the extraction table and limitations.
11. If using AI tools to screen or summarize, verify every included claim against the source text and disclose the tool use.

## Checks (done when)
- Protocol exists and was written before screening.
- Each database query, date and result count is recorded.
- Flow counts add up from identification to inclusion.
- Every included study has an extraction row and a quality rating.
- Every claim in the synthesis cites a specific included study.

## Pitfalls
- Searching one database with one keyword and calling it a review.
- Changing inclusion criteria after seeing results without documenting why.
- Counting multiple papers from the same study as independent evidence.
- Summarizing abstracts only; key limitations are usually in the full text.
- Citing papers from AI-generated summaries without opening them; references can be wrong or invented.
