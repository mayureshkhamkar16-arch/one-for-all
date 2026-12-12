---
name: file-upload-safety
description: Builds safe file upload handling with type checks, size limits, isolated storage, scanning and safe serving so uploads cannot run code or leak data.
category: security
triggers: [file upload security, secure uploads, upload validation, malware scan uploads, image upload, zip bomb, svg xss, presigned url upload]
agents: [security-master, backend-data-master]
---
# Safe file uploads

An upload path where files are size-limited, type-checked by content, stored outside the app with random names, scanned, and served in a way browsers cannot execute.

## When to use
- Adding avatars, documents, attachments, imports or media uploads.
- Accepting archives (zip, tar) or office documents.
- Moving uploads to object storage with presigned URLs.
- After a report of stored XSS or a web shell via upload.

## Steps
1. Set limits early: maximum size at the proxy and app (for example `client_max_body_size 10m;` in nginx), maximum files per request, and per-user quotas.
2. Allowlist types by purpose (for example PNG, JPEG, WebP, PDF). Check the file's magic bytes with a content sniffing library, and treat the client `Content-Type` and extension as hints only.
3. Generate the storage name yourself (random UUID plus an extension derived from the detected type). Never use the client filename in paths; keep it only as escaped display metadata.
4. Store outside the web root, ideally in object storage in a private bucket. For direct uploads, issue presigned URLs that fix the key, content type and maximum size, with a short expiry.
5. Re-encode images server-side (decode and save to a fresh file) to drop embedded payloads and metadata such as GPS location. Set decoder pixel limits to stop decompression bombs.
6. Scan with an antivirus engine (for example ClamAV via `clamdscan`) before marking the file available; quarantine on detection.
7. Archives: cap total uncompressed size and entry count, reject entries with absolute paths or `..`, and do not follow symlinks.
8. Serve safely:
   ```
   Content-Disposition: attachment; filename="report.pdf"
   X-Content-Type-Options: nosniff
   Content-Type: <detected type>
   ```
   Serve user files from a separate domain without the app's cookies. Treat SVG and HTML as dangerous; convert SVG to PNG or serve as attachment only.
9. Authorize downloads per file and use short-lived signed URLs for private content.
10. Log upload events with user, size, detected type and scan result.

## Checks (done when)
- Oversized and wrong-type files are rejected (tested with a renamed executable).
- Stored names are server-generated and files are not reachable under the app's origin.
- Images are re-encoded and metadata stripped.
- Malware scanning runs before files become available.
- Downloads require authorization and send `nosniff` and an explicit type.

## Pitfalls
- Trusting the extension or `Content-Type` header from the client.
- Serving uploads from the main domain, which turns an uploaded HTML or SVG file into stored XSS on your origin.
- Extracting archives without path checks (zip slip) or size caps (zip bomb).
- Public buckets "just for avatars" that later hold invoices.
- Scanning asynchronously but serving the file before the scan completes.
