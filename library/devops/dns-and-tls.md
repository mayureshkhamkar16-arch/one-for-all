---
name: dns-and-tls
description: Configures DNS records, TTLs, DNSSEC and automated TLS certificates with modern settings; use when launching a domain, migrating DNS or fixing certificate errors.
category: devops
triggers: [dns, tls certificate, ssl, lets encrypt, acme, certificate expiry, dns ttl, caa record, hsts, dig]
agents: [devops-master, security-master]
---
# DNS and TLS Done Right

Domains resolve correctly with sensible TTLs, migrations cause no downtime, and every endpoint serves an automatically renewed certificate with modern TLS settings.

## When to use
- Launching a domain or subdomain.
- Moving DNS providers or changing hosting IPs.
- Certificate expired, mismatched, or browsers show TLS warnings.

## Steps
1. Records: `A`/`AAAA` for addresses, `CNAME` for aliases (not allowed at the zone apex; use your provider's ALIAS or flattening), `MX` plus SPF, DKIM and DMARC `TXT` records for mail, `CAA` to restrict which CAs may issue:
```
example.com.  3600 IN CAA 0 issue "letsencrypt.org"
```
2. TTLs: 300 to 3600 seconds normally. Lower to 60 to 300 at least one old TTL before a planned change, then raise afterward.
3. Migrating DNS providers: copy every record, verify against the new nameservers with `dig @<new-ns> example.com ANY`-style queries per record type, then change NS at the registrar; keep the old zone running until the old NS TTL has passed.
4. Enable registrar lock and MFA on the registrar account; enable DNSSEC if your registrar and DNS provider both support it, and follow their key rollover process.
5. Automate certificates with ACME (Let's Encrypt or another ACME CA) via cert-manager on Kubernetes, Caddy, Certbot, or your cloud's managed certificates. Use DNS-01 challenges for wildcards or private hosts.
6. TLS settings: TLS 1.2 and 1.3 only, modern AEAD ciphers, OCSP stapling where supported, full chain served.
7. Add HSTS once HTTPS works everywhere: `Strict-Transport-Security: max-age=31536000; includeSubDomains`. Add `preload` only after confirming every subdomain supports HTTPS, since removal is slow.
8. Redirect HTTP to HTTPS with 301, except ACME HTTP-01 challenge paths if you use them.
9. Monitor expiry: alert at 21 and 7 days before expiry for every public endpoint, and watch Certificate Transparency logs for unexpected certificates on your domains.
10. Debug:
```bash
dig +short example.com A
dig +trace example.com
openssl s_client -connect example.com:443 -servername example.com </dev/null | openssl x509 -noout -dates -subject -issuer
```

## Checks (done when)
- `dig` from public resolvers returns the expected records for every hostname.
- Every endpoint serves a valid chain, TLS 1.2 or higher only, and renews automatically.
- Expiry alerts exist and a test alert fires.
- CAA, SPF, DKIM and DMARC records are present for the main domain.
- Registrar account has MFA and transfer lock.

## Pitfalls
- Changing records without lowering TTL first leaves users on the old address for hours.
- CNAME at the zone apex or alongside other records at the same name breaks resolution.
- Certificates installed by hand expire silently; automate or alert.
- Missing intermediate certificate works in some browsers and fails in others and in API clients.
- HSTS preload on a domain with HTTP-only subdomains locks users out of them.
