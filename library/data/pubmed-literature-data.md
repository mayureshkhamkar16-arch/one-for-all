---
name: pubmed-literature-data
description: Searches and retrieves PubMed biomedical literature with E-utilities, MeSH terms, field tags and history paging into a reproducible dataset.
category: data
triggers: [pubmed, medline, e-utilities, mesh terms, biomedical literature, esearch, efetch, pmid]
agents: [research-streams, source-verifier]
---
# PubMed literature data with E-utilities

A documented PubMed search that returns a complete, deduplicated set of records with abstracts and MeSH terms ready for screening or analysis.

## When to use
- Retrieving biomedical papers for a literature review or evidence summary.
- Building a dataset of articles on a condition, drug, gene or method.
- Converting a list of PMIDs, DOIs or PMC ids into metadata.
- Monitoring new publications on a topic.

## Steps
1. Register for an NCBI API key if you will make many requests and pass it as `api_key` read from env (`<NCBI_API_KEY>`). Include the `tool` and `email` parameters as NCBI requests (use a generic contact). Respect the rate limits in NCBI docs (lower without a key).
2. Draft the query with field tags and test it in the PubMed web interface first:
   ```
   ("Diabetes Mellitus, Type 2"[mh] OR "type 2 diabetes"[tiab])
   AND (metformin[tiab] OR "Metformin"[mh])
   AND ("2015/01/01"[dp] : "2024/12/31"[dp])
   ```
   Combine MeSH (`[mh]`) for indexed records and title/abstract terms (`[tiab]`) for recent records not yet indexed.
3. Search with history: `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=<query>&usehistory=y&retmax=0`. Read `Count`, `WebEnv` and `QueryKey` from the response.
4. Fetch in batches using the history: `efetch.fcgi?db=pubmed&query_key=<k>&WebEnv=<env>&retstart=0&retmax=200&retmode=xml`. Loop `retstart` until you reach `Count`.
5. Parse the XML for PMID, title, abstract sections, journal, publication date, authors and affiliations, MeSH headings, publication types and article ids (DOI, PMC id).
6. Use `elink` for related articles or links to PMC, and the PMC id converter service to map between PMID, PMCID and DOI. Full text is only available for open access PMC articles; respect their licenses.
7. Filter by publication type when needed (for example `randomized controlled trial[pt]`), and flag retractions and errata using publication types and comment or correction fields.
8. Save the exact query string, search date, `Count` and raw XML with the dataset. Rerun the same query later to find new records by date.
9. Deduplicate against other databases (Embase, Cochrane, OpenAlex) by DOI and PMID before screening.

## Checks (done when)
- The final query string and run date are recorded.
- Number of fetched records equals `Count` from `esearch`.
- Requests stay within NCBI rate limits with retry on errors.
- Retractions are flagged in the dataset.
- Duplicates across sources are removed with a documented rule.

## Pitfalls
- Relying only on MeSH terms misses the newest, not yet indexed papers.
- Not using history paging and hitting limits on large result sets.
- Treating PubMed as covering all biomedical literature; reviews usually need several databases.
- Using findings to give medical advice; summaries are research input only, and clinical decisions should involve a qualified professional.
- Ignoring publication date fields differences (electronic vs print date) when filtering by year.
