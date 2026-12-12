---
name: bioinformatics-gene-lookup
description: Looks up genes, transcripts and proteins across NCBI, Ensembl, UniProt and HGNC with stable ids, correct species and genome assembly.
category: data
triggers: [gene lookup, gene symbol, ensembl id, uniprot, ncbi gene, hgnc, gene annotation, id mapping]
agents: [research-streams, source-verifier, integrations]
---
# Gene, transcript and protein lookup

Gene lists resolved to stable identifiers with species, assembly and source versions recorded, so downstream analysis joins the right records.

## When to use
- Converting gene symbols from a paper or spreadsheet into stable ids.
- Annotating genes with location, function, transcripts or protein data.
- Mapping between Ensembl, NCBI Gene (Entrez) and UniProt identifiers.
- Checking that a gene list uses current approved symbols.

## Steps
1. Fix species and assembly first: record the organism (with taxonomy id, for example 9606 for human) and genome assembly (for example GRCh38 vs GRCh37). Coordinates differ between assemblies.
2. Normalize symbols: for human, check approved symbols, previous symbols and aliases with HGNC (REST service at `rest.genenames.org`, for example `/fetch/symbol/BRCA2` with an `Accept: application/json` header). For other species use the matching nomenclature authority.
3. Resolve to stable ids:
   - Ensembl REST: `https://rest.ensembl.org/lookup/symbol/homo_sapiens/BRCA2?content-type=application/json` returns the Ensembl gene id (ENSG...), location and biotype.
   - NCBI Gene: E-utilities `esearch.fcgi?db=gene&term=BRCA2[sym] AND 9606[taxid]` then `esummary` for details.
   - UniProt REST: `https://rest.uniprot.org/uniprotkb/search?query=gene:BRCA2+AND+organism_id:9606+AND+reviewed:true&format=json` for curated protein entries.
4. Use the providers' batch or id mapping services (for example UniProt ID mapping, Ensembl BioMart) for lists instead of one request per gene, and respect their rate limits.
5. Handle ambiguity: one symbol may map to several genes, aliases may collide, and spreadsheet software may have converted symbols to dates (for example SEPT1, MARCH1). Flag unmapped and multi-mapped symbols for manual review rather than guessing.
6. Choose the transcript deliberately when needed: canonical or MANE Select transcripts for human are common defaults; state which you used.
7. Record source and release versions (Ensembl release number, UniProt release, download date) with the output table.
8. Store results with columns: input symbol, approved symbol, Ensembl id, NCBI Gene id, UniProt accession, chromosome, start, end, strand, assembly, mapping status.
9. For variant interpretation, use dedicated resources (for example ClinVar, gnomAD) and expert review; lookups alone are not clinical evidence.

## Checks (done when)
- Every row states species, assembly and source release.
- Unmapped and multi-mapped inputs are listed, not silently dropped.
- Spreadsheet date-conversion damage was checked for.
- A sample of mappings was verified manually in the source web pages.
- Ids, not symbols, are used as join keys downstream.

## Pitfalls
- Mixing GRCh37 and GRCh38 coordinates in one analysis.
- Joining datasets on gene symbols, which change over time.
- Taking the first search hit for ambiguous aliases.
- Using unreviewed protein entries when curated ones exist, without saying so.
- Presenting gene annotations as medical advice; clinical questions need a qualified professional such as a clinical geneticist.
