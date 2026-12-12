---
name: pdf-document-processing
description: Processes PDFs at scale: inspect, split, merge, OCR scans, extract text and tables, and validate output with open-source command-line and Python tools.
category: operations
triggers: [extract text from pdf, ocr scanned pdf, merge pdfs, split pdf, pdf tables, parse invoices pdf, batch pdf, pdf to text]
agents: [backend-data-master, ai-engineering-master]
---
# PDF Document Processing

A batch of PDFs is turned into clean, validated text, tables or split and merged files with a log of anything that failed.

## When to use
- Extracting data from invoices, statements or reports in PDF.
- Scanned documents need searchable text.
- Combining or splitting many files.
- Feeding documents into search or a language model.

## Steps
1. Inspect before processing. Poppler and qpdf tools are common:

```bash
pdfinfo in.pdf            # pages, encryption, producer
pdffonts in.pdf           # no fonts usually means scanned images
qpdf --check in.pdf       # structural problems
```

2. Decide the path per file: has a text layer -> extract directly; no fonts or garbled text -> OCR first.
3. OCR scanned files, keeping existing text pages untouched:

```bash
ocrmypdf -l eng --skip-text in.pdf out.pdf
```

   Set the language pack to the document language; install it first.
4. Extract text preserving layout:

```bash
pdftotext -layout in.pdf out.txt
```

5. Extract tables in Python with `pdfplumber` (`page.extract_tables()`), then validate column counts and numeric types. Expect to tune per template.
6. Split and merge with qpdf:

```bash
qpdf in.pdf --pages . 1-3 -- first3.pdf
qpdf --empty --pages a.pdf b.pdf -- merged.pdf
```

7. For password-protected files you are authorized to open, pass the password from an environment variable, never in shared scripts or logs.
8. Validate outputs: page counts match, totals in extracted invoices sum correctly, required fields present. Route failures to a review queue with the reason.
9. Log per file: source hash, path taken (text or OCR), pages, fields extracted, validation result.

## Checks (done when)
- Every input has a log line with path taken and result.
- Scanned files produce searchable text (spot-check with `pdftotext`).
- Extracted numeric fields pass type and total checks.
- Split and merged files have the expected page counts.
- Failures are in a review queue, not silently dropped.

## Pitfalls
- Running OCR on files that already have text, which can degrade them; use `--skip-text` or check fonts first.
- Trusting `pdftotext` reading order on multi-column layouts; check with `-layout` and sample review.
- Assuming one table extraction setting fits all templates.
- Writing processed confidential documents to shared temp folders; use a private working directory and delete after.
- Running tools on untrusted PDFs with outdated versions; keep parsers patched and process in an isolated environment.
