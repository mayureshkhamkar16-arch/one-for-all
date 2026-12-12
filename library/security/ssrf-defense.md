---
name: ssrf-defense
description: Prevents server-side request forgery in features that fetch URLs by using allowlists, resolved-IP checks, redirect control and egress isolation.
category: security
triggers: [ssrf, server side request forgery, url fetch security, webhook url validation, metadata endpoint, imdsv2, link preview security, internal network access]
agents: [security-master, backend-data-master, devops-master]
---
# SSRF defense

Any feature that makes the server fetch a user-supplied URL can only reach intended external hosts, never internal services, cloud metadata or localhost.

## When to use
- Building webhooks, link previews, URL imports, image fetch by URL, PDF rendering of pages, or OAuth callbacks to custom hosts.
- Letting an LLM agent or tool fetch web pages.
- Integrating with user-configured endpoints (custom SMTP, S3-compatible storage, SSO metadata URLs).
- Running on cloud instances with a metadata service.

## Steps
1. Prefer a strict allowlist of hosts when the use case allows it (for example a known list of partner domains).
2. For open URL fetching, validate in this order:
   - Parse with a standard URL parser; allow only `https` (and `http` if required); reject credentials in the URL.
   - Resolve the hostname yourself and check every returned address.
   - Reject loopback (127.0.0.0/8, ::1), private (10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16, fc00::/7), link-local (169.254.0.0/16, fe80::/10), carrier-grade NAT (100.64.0.0/10), 0.0.0.0/8, multicast and IPv4-mapped IPv6 forms of these.
3. Connect to the IP you checked, not to the hostname again, to defeat DNS rebinding. Many HTTP clients let you supply a custom resolver or connect address while keeping the Host header and TLS name.
4. Disable automatic redirects, or follow manually with the same checks on each hop and a small hop limit.
5. Set tight limits: connect and total timeouts (for example 3 s and 10 s), maximum response size, allowed content types.
6. Run fetchers in an isolated network segment or through an egress proxy that enforces the same deny list, so a bug in app code is not enough.
7. Harden cloud metadata: on AWS require IMDSv2 (`HttpTokens=required`) with a hop limit of 1; on other clouds use the provider's equivalent protections and block the metadata address from fetcher workloads.
8. Do not return raw fetched content or detailed errors to the user; that turns blind SSRF into readable SSRF.
9. Test with payloads: `http://127.0.0.1`, `http://[::1]`, `http://169.254.169.254/`, decimal and hex IP forms, a domain that resolves to a private IP, and a redirect to an internal address.

## Checks (done when)
- All test payloads above are rejected, including the redirect and DNS cases.
- The connection uses the validated IP.
- Fetcher workloads cannot reach the metadata service or internal subnets at the network level.
- Timeouts and size limits are enforced.
- Error messages to users do not reveal internal responses.

## Pitfalls
- Validating the hostname string with a regex instead of resolving it.
- Checking the IP then letting the HTTP client resolve again (time-of-check to time-of-use).
- Following redirects by default.
- Blocking only 169.254.169.254 and forgetting IPv6 and alternative encodings.
- Allowing `file://`, `gopher://` or other schemes through a generic fetch library.
