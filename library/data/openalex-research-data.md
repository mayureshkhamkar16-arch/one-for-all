---
name: openalex-research-data
description: Queries the OpenAlex scholarly API for works, authors, institutions and topics with filters, cursor paging and clean exports for bibliometric analysis.
category: data
triggers: [openalex, scholarly data, citation data, bibliometrics, research papers api, author publications, institution research output, open access papers]
agents: [research-streams, source-verifier, backend-data-master]
---
# Research data from OpenAlex

A reproducible dataset of papers, authors or institutions pulled from OpenAlex with documented filters, complete paging and deduplicated records.

## When to use
- Building a list of papers on a topic for review or analysis.
- Counting publications or citations by year, institution, country or topic.
- Finding an author's or institution's works with stable identifiers.
- Enriching a list of DOIs with metadata, open access status and citations.

## Steps
1. Read the current OpenAlex API docs for rate limits, the polite pool and whether an API key is required for your volume; add a contact email to requests if the docs ask for it (use a generic team address, not a personal one).
2. Pick the entity endpoint: `/works`, `/authors`, `/sources`, `/institutions`, `/topics`, `/funders`. Look up single records by id or external id, for example `https://api.openalex.org/works/doi:10.1234/abcd`.
3. Search and filter works:
   ```
   https://api.openalex.org/works?search=soil%20microbiome
     &filter=publication_year:2019-2024,is_oa:true,type:article
     &select=id,doi,title,publication_year,cited_by_count,authorships
     &per-page=200&cursor=*
   ```
   Use `filter` for exact fields and `search` for text relevance. Use `select` to fetch only needed fields.
4. Page through all results with cursor paging: start with `cursor=*` and repeat with `meta.next_cursor` until it is null. Plain `page` paging is limited to the first results only.
5. Resolve entities by id rather than by name. Author names are ambiguous; look up the author first (`/authors?search=...`), confirm by affiliation and ORCID, then filter works with `authorships.author.id:A...`.
6. Use `group_by` for counts without downloading records, for example `/works?filter=...&group_by=publication_year`.
7. Abstracts come as an inverted index (`abstract_inverted_index`); rebuild text by placing each word at its positions. Some works have no abstract.
8. Save raw JSON responses with the query URL and retrieval date, then flatten to tables (works, authorships, concepts or topics) for analysis.
9. Deduplicate: the same paper can appear as preprint and journal version; group by DOI and by normalized title plus first author and year.
10. Validate a sample against publisher pages or another index (Crossref, PubMed) and report coverage limits.

## Checks (done when)
- Query URLs, filters and retrieval date are saved with the dataset.
- Cursor paging reached the end (record count equals `meta.count` for the query).
- Authors and institutions are identified by OpenAlex ids, not only names.
- Duplicates between versions are handled and the rule is documented.
- A sample of records was checked against a second source.

## Pitfalls
- Counting by author name merges different people or splits one person.
- Comparing citation counts across fields or years without normalization.
- Treating OpenAlex as complete; coverage and metadata quality vary by field, region and language.
- Hammering the API with parallel requests; respect documented limits and back off on 429.
- Data snapshots change over time; results are reproducible only with the saved raw data.
