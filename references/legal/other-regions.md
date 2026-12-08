# Legal pack: global

Starting points only. Verify current text and dates before relying on any item (UC-03). This file covers the world outside India (which has its own pack in `india.md`). Every entry follows the same fields so the orchestrator and `legal-compliance` agent can read it uniformly.

For each jurisdiction:
- **Privacy law.** Name, scope trigger, notice, consent, DSAR window, breach window, cross-border rules.
- **Consumer law.** Returns, warranties, deceptive practices.
- **Tax on digital sales.** VAT or sales-tax trigger for foreign sellers.
- **Accessibility.** Statutory baseline.
- **Marketing.** Email, SMS, cookie, and AI-content rules.
- **Children and sensitive sectors.** Age gates, health, fintech, gambling.

## European Union (all 27 member states plus the EEA via EFTA)

- **GDPR and ePrivacy.** Lawful basis for every processing activity. Notice at collection. Explicit opt-in for non-essential cookies. DSAR within one month (extendable by two). Breach notice to the supervisory authority within 72 hours. Vendor DPA mandatory. International transfers need SCCs or an adequacy decision. Fines up to 4% of global turnover.
- **EU Consumer Rights Directive.** 14-day no-reason return for distance sales. Clear price, total cost, and total subscription term pre-checkout.
- **VAT.** Non-EU sellers register for VAT once sales to EU consumers cross about EUR 10,000 per year; One-Stop-Shop (OSS/IOSS) reduces filings to one country.
- **EU Accessibility Act.** Applies to many consumer services since 28 June 2025. WCAG 2.1 AA baseline for public bodies and most consumer-facing digital services.
- **EU AI Act.** Prohibited practices live; transparency and GPAI duties phased in through 2027. Deployers of high-risk AI need risk management, logging, and human oversight.
- **Digital Services Act and Digital Markets Act.** Notice-and-action for illegal content; dark pattern restrictions.
- **Marketing.** Opt-in for commercial email (Article 13 ePrivacy). SMS same rule. Prior consent for behavioural advertising cookies.

## United Kingdom

- **UK GDPR and Data Protection Act 2018.** Same shape as EU GDPR, overseen by the ICO. International transfers use the UK Addendum to EU SCCs or IDTA.
- **PECR.** Cookie and electronic marketing. Opt-in for non-essential cookies; soft opt-in for email to existing customers.
- **Consumer Rights Act 2015.** Returns, digital content, fit-for-purpose warranties.
- **VAT.** Register once distance sales to UK consumers exceed GBP 90,000 (as of 2024-25, verify). Marketplace rules may put VAT on the platform.
- **Equality Act 2010.** Covers digital accessibility; WCAG 2.1 AA is the practical baseline.
- **Age-Appropriate Design Code.** 15 standards if the service is likely accessed by under-18s.
- **CAP Code.** ASA enforces advertising, including influencer and AI-generated content disclosures.

## United States (federal plus state)

- **Federal:** no omnibus privacy law. **COPPA** for under-13 data. **GLBA** (financial) and **HIPAA** (health). **CAN-SPAM** for commercial email (opt-out required, physical postal address in every mail). **TCPA** for SMS and automated calls (explicit prior consent, up to USD 1,500 per text). **FTC Act Section 5** for deceptive practices, including dark patterns and fake reviews (2023 rule).
- **State privacy laws live:** California (CCPA and CPRA), Virginia (VCDPA), Colorado (CPA), Connecticut (CTDPA), Utah (UCPA), Texas (DPDPA), Oregon, Montana, Iowa, Tennessee, Delaware, New Jersey, New Hampshire, Nebraska, Minnesota. New states added each legislative session. All require notice at collection and opt-out of sale, share, and targeted advertising. California, Colorado, and Connecticut honour the Global Privacy Control signal.
- **Children:** COPPA federal, plus California Age-Appropriate Design Code Act.
- **Sales tax:** post-Wayfair, sellers hit economic nexus once sales to a state cross roughly USD 100,000 per year or 200 transactions (varies by state). Marketplaces collect in most states.
- **Accessibility:** **ADA Title III** applies to public accommodations; web accessibility lawsuits run in the thousands per year. WCAG 2.1 AA is the practical baseline.

## Canada

- **PIPEDA** federally; **Quebec Law 25** is stricter (explicit consent, DPO, privacy by default, mandatory privacy impact assessments). **BC PIPA** and **Alberta PIPA** for intra-provincial. Breach notice "as soon as feasible" plus record-keeping.
- **CASL.** One of the strictest anti-spam laws worldwide. Express consent before commercial electronic messages; keep consent records for three years. Fines up to CAD 10 million.
- **ACA and provincial codes.** Accessibility: Accessible Canada Act (ACAD) plus AODA in Ontario (WCAG 2.0 AA for many organisations).
- **Sales tax:** GST/HST registration threshold CAD 30,000 of taxable supplies; digital-services simplified registration for non-residents.

## Australia

- **Privacy Act 1988** and the Australian Privacy Principles. Notifiable Data Breaches scheme. Children's Online Privacy Code expected (verify current status).
- **Spam Act 2003.** Opt-in for commercial electronic messages, clear unsubscribe.
- **Australian Consumer Law.** Non-excludable consumer guarantees; misleading or deceptive conduct prohibited.
- **GST:** register once turnover crosses AUD 75,000. "Netflix tax" applies to foreign digital-service sellers.
- **Accessibility:** Disability Discrimination Act 1992; WCAG 2.1 AA is the common baseline.

## New Zealand

- **Privacy Act 2020.** Notifiable breaches, cross-border transfer limits.
- **Fair Trading Act** for consumer protection.
- **GST:** register once NZD 60,000 of supplies; non-resident digital-service sellers register separately.

## Brazil

- **LGPD.** GDPR-shaped. ANPD enforces. Breach notice "within a reasonable period". International transfers need adequacy, SCCs, or explicit consent.
- **CDC (Consumer Code).** Strong consumer protections; 7-day cooling off for distance sales.
- **ICMS and ISS** for digital goods and services; rules vary by state and municipality.
- **Brazil Marco Civil** for Internet platforms.

## Mexico

- **LFPDPPP.** Privacy notice (aviso de privacidad) has mandatory fields. INAI enforces.
- **IVA:** 16% on digital services sold to Mexican residents since 2020 for foreign suppliers.

## Argentina, Chile, Colombia (LatAm Cluster)

- **Argentina Ley 25.326**; **Chile Ley 19.628** (reformed); **Colombia Ley 1581**. All GDPR-shaped. Habeas Data rights in each.
- Digital-service VAT or ISR withholding applies in each.

## Japan

- **APPI.** Amended 2022 and 2024. Breach notice to the PPC and to data subjects. Cross-border transfer requires equivalent-standard assessment.
- **Act on Specified Commercial Transactions.** Mandatory display of seller name, address, price.
- **Consumption tax:** 10%; foreign digital services use the reverse charge or Specified Services Provider registration.
- **Accessibility:** JIS X 8341-3 aligns with WCAG.

## South Korea

- **PIPA.** Strictest among APAC in some respects. Consent-separation rules (purpose, required/optional, retention). Must provide processing status on request.
- **ICT Act** for marketing messages.
- **VAT:** 10%; foreign digital-service sellers register through the Simplified VAT system.

## China

- **PIPL plus Cybersecurity Law plus Data Security Law.** Separate consent for sensitive data and for cross-border transfer. Security assessment or Standard Contract required for transfers of Chinese-resident data. Fines up to 5% of prior-year revenue.
- **ICP filing** needed to host a site on mainland Chinese infrastructure.
- **E-commerce Law** rules for marketplaces, returns, and reviews.
- **Great Firewall:** Western ad, analytics, and font services may be blocked; plan for local CDN, fonts, and analytics.

## Singapore

- **PDPA.** Reformed 2021, mandatory breach notice. Do Not Call Registry for SMS and telemarketing.
- **GST:** 9%; overseas vendor registration for B2C digital services.
- **Spam Control Act** for unsolicited email and SMS.

## Thailand

- **PDPA** (2022). GDPR-shaped, DPO required for large-scale processing.
- **VAT:** 7%; foreign digital-service sellers register.

## Indonesia

- **PDP Law** (2022, in force 2024). ID resident data, notice, consent, breach notice.
- **PPN (VAT):** 11%; foreign digital-service sellers registered as PMSE collect VAT.

## Vietnam

- **Decree 13/2023 on Personal Data Protection.** Data-protection impact assessments for most processing. Cross-border data impact assessment filings with MPS.
- **VAT:** 10%; foreign digital-service sellers register.

## Philippines

- **Data Privacy Act 2012 (DPA).** NPC enforces. Mandatory breach notice within 72 hours.
- **E-Commerce Act 8792**; **Consumer Act 7394.**
- **VAT:** 12%; foreign digital-service VAT rules effective 2024 (verify date).

## Malaysia

- **PDPA 2010** (amended 2024). Data protection notice; cross-border transfer newly tightened.
- **SST:** 6-10% depending on service category.

## UAE (Federal + DIFC + ADGM)

- **Federal PDPL (Decree-Law 45/2021).** Consent, purpose limitation, data subject rights; Data Office in the UAE for foreign controllers.
- **DIFC Data Protection Law** aligns with GDPR; ADGM separate but similar.
- **VAT:** 5%, applies to foreign digital-service providers.
- **Marketing:** opt-in for commercial messages, TRA rules for SMS and calls.
- **Content rules:** restrict certain imagery and phrases; verify locally before launch.

## Saudi Arabia

- **PDPL** (in force September 2024). GDPR-shaped. SDAIA enforces. Localisation is important for government and health data.
- **VAT:** 15% including on foreign digital services.
- **CITC** rules for electronic commerce, OTT and marketing.

## Qatar, Kuwait, Oman, Bahrain

- **Qatar Law 13/2016**; **Bahrain PDPL (Law 30/2018)**; **Oman Royal Decree 6/2022**; **Kuwait data protection regulation 2021**. Each defines consent, breach, and cross-border rules distinctly; verify per project.

## Israel

- **Protection of Privacy Law** and 2024 regulations. Database registration still required in some cases.
- **Breach notice** to the Privacy Protection Authority.
- **VAT:** 17% on digital services sold to Israeli consumers.

## Turkey

- **KVKK (Law 6698).** Data-controller registration (VERBIS) often required. Explicit consent for cross-border.
- **Consumer Protection Law 6502.** 14-day withdrawal right for distance sales.
- **VAT (KDV):** 20%; foreign digital-service sellers register.

## Russia

- **Federal Law 152-FZ.** Data localisation for personal data of Russian citizens: primary storage in Russia. Roskomnadzor enforces.
- **VAT:** 20% on foreign digital-service providers.

## South Africa

- **POPIA.** Mandatory breach notice, DPO (Information Officer) required, cross-border transfer rules.
- **CPA** for consumer protection.
- **VAT:** 15%; non-residents register once digital-service supplies cross ZAR 1 million per year.

## Nigeria

- **NDPA (2023)** and NDPR. NDPC enforces, DPO required for sensitive processing.
- **VAT:** 7.5%; non-resident supplier rules apply to digital services since 2020.

## Kenya

- **Data Protection Act 2019** and 2021 regulations. ODPC enforces. Mandatory registration of controllers and processors.
- **VAT:** 16%; digital-service tax 1.5% on non-resident platforms.

## Egypt

- **Law 151/2020 on Personal Data Protection.** License from the Data Protection Centre required for certain processing.
- **VAT:** 14%; non-resident digital services via VAT Simplified Registration.

## Switzerland

- **revFADP** (new Federal Act on Data Protection, in force 1 Sep 2023). Not EU but adequacy-recognised; cross-border rules apply.
- **VAT:** 8.1%; foreign digital-service sellers register once CHF 100,000 of global turnover.

## Norway, Iceland, Liechtenstein

- EEA members, follow EU GDPR via the EEA Agreement.

## Germany, France, Spain, Italy, Netherlands, Sweden, Poland (EU member specifics)

- Each layers national law onto GDPR. Germany: BDSG, works council co-determination for employee data. France: CNIL guidance, strict cookie rules (Rejecter votre consentement must be as easy as accepting). Spain: Organic Law 3/2018, LSSI for cookies and e-commerce. Italy: Codice Privacy. Netherlands: UAVG. Sweden: Dataskyddslagen. Poland: UODO strong on fines.

## Routing rule for the orchestrator

Pick jurisdictions from:
1. Country of incorporation of the business.
2. Country of users (B2C) or counterparties (B2B).
3. Country of hosting and data residency.
4. Any sector trigger (health, fintech, children, education, gambling).

Then open the matching section above and the sector packs (`health.md`, `fintech.md`, `kids.md`). For India, open `india.md`. Report risk, do, avoid, escalate-when per item; tag each cited rule VERIFIED, REPORTED, or UNVERIFIED. End with: "This is guidance, not a lawyer's opinion."
