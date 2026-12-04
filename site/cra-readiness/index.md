---
title: "CRA readiness kit for software and IoT makers | Jeiperd"
description: "EU Cyber Resilience Act readiness for small software and IoT makers: free applicability check, US$199–499 kit, fixed-price setup. Check if it applies."
url: "https://n17-servicio-kit-cra.vercel.app/cra-readiness/"
lang: "en"
updated: "2026-12-04"
---

## Does the CRA apply, and what comes first?

Ten quick answers. The result is an orientation, not legal advice: scope and classification need a lawyer. Calculated in your browser; the button only opens an email with your answers.

Orientation

—

Why

What comes first

Best fit

## Deadlines

| Date | What applies | Source |
| 11 Sep 2026 | Report actively exploited vulnerabilities and severe incidents: early warning 24 h, notification 72 h, final report 14 days after a fix (vulnerability) or one month after the notification (incident). Also for products already on the market. | [European Commission](https://digital-strategy.ec.europa.eu/en/policies/cra-reporting) · [FAQ](https://ec.europa.eu/newsroom/dae/redirection/document/122331) |
| 11 Dec 2027 | Essential requirements, vulnerability handling, technical documentation, conformity assessment, CE marking. | [European Commission](https://digital-strategy.ec.europa.eu/en/policies/cra-summary) · [FAQ](https://ec.europa.eu/newsroom/dae/redirection/document/122331) |

## What the kit covers, and what needs a lawyer

### The kit and I cover

- Signed SBOM (CycloneDX + SPDX) on every release
- Vulnerability scan and register, VEX
- Coordinated disclosure policy and security.txt
- 24/72-hour reporting runbook, drafts and a drill
- Secure distribution: signed artifacts

### You and a lawyer decide

- Whether the CRA applies to your product
- Classification: default, important (Annex III) or critical (Annex IV)
- Risk assessment and support period
- Conformity assessment, EU declaration, CE marking

## Offer

### Kit · Starter

US$199

- GitHub Actions workflow: SBOM, scan, keyless signing
- security.txt generator and validator
- CVD policy EN + ES
- Reporting runbook and drafts
- Step-by-step guide

### Kit · Team

US$499

- Everything in Starter
- Advisory, support-period and register templates
- Recorded drill walkthrough
- One 30-minute review call

### Implementation

from US$2,000

- Set up in your CI by pull request
- Your security.txt and CVD policy live
- A reporting drill with your team
- Register and VEX started
- US$2,000–6,000 by number of products

Opening prices, to be validated with the first clients. Only for teams that work in English or Spanish.

## Proof: the open kit, tested

- 3 releases of the demo product, 113 components each, signed CycloneDX and SPDX SBOMs: 6/6 signatures verify and a tampered SBOM does not.
- The seeded dependency (pyyaml 5.3.1, CVE-2020-14343, Critical) was found only in v1.1.0 and gone in v1.2.0.
- Checked against CISA KEV: not listed. The drill assumed evidence of exploitation and produced the 3 drafts: early warning 2026-11-13, notification 2026-11-15, final report 2026-12-04.
- Verification criteria met: 15/15.

[See the PP14 case study](https://pp14-kit-cra.vercel.app/cra-kit/) [Article: CRA reporting in 24/72 hours for a 5-person dev team](https://n17-servicio-kit-cra.vercel.app/blog/cra-reporting-24-72-hours/)

## What I don't do

- Legal advice, product classification or conformity assessment
- Say that your product complies
- Send anything to ENISA or a CSIRT on your behalf
- Work in German or French

## Documents

- [Project contract (draft)](https://n17-servicio-kit-cra.vercel.app/docs/CONTRATO.md)
- [Digital kit product page (draft)](https://n17-servicio-kit-cra.vercel.app/docs/CREEM-PRODUCTO.md)
- [Kit: step-by-step guide](https://n17-servicio-kit-cra.vercel.app/docs/kit-premium/GUIA-PASO-A-PASO.md)
- [Kit: security advisory template](https://n17-servicio-kit-cra.vercel.app/docs/kit-premium/AVISO-SEGURIDAD.md)
- [Kit: support period statement](https://n17-servicio-kit-cra.vercel.app/docs/kit-premium/PERIODO-SOPORTE.md)
- [Kit: vulnerability register (CSV)](https://n17-servicio-kit-cra.vercel.app/docs/kit-premium/REGISTRO-VULNERABILIDADES.csv)

## Questions

### We are a 4-person team. Does this apply to us?

Yes: the CRA has no size exemption for reporting. According to the Commission summary, micro and small enterprises cannot be fined for missing the 24-hour early warning, but the other deadlines apply.

### We only make a SaaS.

Standalone SaaS is generally not a product with digital elements. If your cloud is the backend a device or app needs, it can be in scope as remote data processing. Check with a lawyer.

### Do you need access to our code?

For the project, read access to the repository and the right to open pull requests. No production access, ever.

### How much does a CRA readiness kit cost for a small software or IoT team?

The Starter kit is US$199 and the Team kit is US$499. Implementation in your own CI starts at US$2,000 and runs US$2,000–6,000 depending on the number of products; these are opening prices, to be validated with the first clients.

### What is the difference between the US$199 Starter kit and the US$499 Team kit?

Starter includes the GitHub Actions workflow for SBOM, scanning and keyless signing, a security.txt generator, a CVD policy in English and Spanish, reporting drafts and a step-by-step guide. Team adds advisory, support-period and register templates, a recorded drill walkthrough and one 30-minute review call.

### Which Cyber Resilience Act decisions does the kit leave to me and my lawyer?

Whether the CRA applies to your product, its classification (default, important or critical), the risk assessment and support period, and conformity assessment, EU declaration and CE marking. The orientation tool on the page is not legal advice.

### Will you send our 24-hour early warning to ENISA or a CSIRT for us?

No. The kit gives you a 24/72-hour reporting runbook, drafts and a drill, but nothing is sent to ENISA or a CSIRT on your behalf.

### What does the CRA implementation package include beyond the kit?

It is set up in your CI by pull request, your security.txt and CVD policy go live, your team runs a reporting drill, and the vulnerability register and VEX are started. It costs from US$2,000, in a US$2,000–6,000 range by number of products.

### Can you help a German- or French-speaking team prepare for the CRA?

No. The service is only for teams that work in English or Spanish; working in German or French is on the list of things I don't do.

### When did Cyber Resilience Act vulnerability reporting start to apply?

Reporting of actively exploited vulnerabilities and severe incidents applies from 11 September 2026. The regulation entered into force on 10 December 2024 and everything else applies from 11 December 2027.

### Do CRA reporting duties cover products we already sold before 2027?

Yes. According to the Commission FAQ, the reporting obligation also covers products already on the market, not only those placed on the market after December 2027.

### What are the CRA deadlines after we learn a vulnerability is actively exploited?

An early warning within 24 hours of becoming aware, a notification within 72 hours, and a final report no later than 14 days after a corrective measure is available.

### How is reporting a severe incident under the CRA different from reporting a vulnerability?

The 24-hour early warning and 72-hour notification are the same, but the final report for a severe incident is due within one month of the notification instead of 14 days after a fix.

### Where are CRA vulnerability reports submitted?

Through ENISA's Single Reporting Platform. The kit prepares drafts and a runbook, but you approve and send them yourselves.

### Does a scanner finding count as an actively exploited vulnerability under the CRA?

No. According to the Commission FAQ, it needs reliable evidence that a malicious actor used it; a scanner hit or a good-faith researcher report with no sign of exploitation is not enough. You still fix it, but you don't have to notify it.

### What should a small dev team have ready before its first CRA reporting night?

A signed SBOM for every release, a scanner that runs on those SBOMs, a security.txt and disclosure policy, one owner and one deputy with platform access, your CSIRT written down, and three pre-filled drafts.

### What does the free CRA orientation tool on the page tell me?

Ten quick questions give one of three results, likely, probably not, or unclear and worth a lawyer, plus what to do first and the best-fit offer. It runs in your browser and is an orientation, not legal advice.

### Why does the orientation tool send some answers to a lawyer instead of saying the CRA doesn't apply?

Products under sector laws, standalone SaaS and non-commercial open source depend on details the tool can't judge, so it marks them as unclear and suggests checking with a lawyer.

### Is my medical device or vehicle software covered by the CRA or by its own sector law?

Products covered by sector laws such as medical devices, motor vehicles, civil aviation or marine equipment may be excluded, and the orientation tool flags them for a lawyer to confirm.

### We already sell a connected device but have no reporting process: what comes first?

Reporting. It already applies to products on the market, so the tool puts an owner, a deputy, drafts and a drill ahead of the December 2027 requirements.

### What is an SBOM and why does the CRA kit generate two formats?

An SBOM is a list of every component in a release. The kit produces CycloneDX and SPDX, the two common formats, so you can answer which releases ship a vulnerable library by searching instead of digging.

### Which tools does the kit's GitHub Actions workflow use?

Syft generates the CycloneDX and SPDX SBOMs, Grype scans them for vulnerabilities and Sigstore cosign signs them without long-lived keys, on every tag.

### What does keyless signing with Sigstore mean for our release artifacts?

The artifacts are signed with a short-lived credential tied to your CI identity instead of a private key you must store and protect. Anyone can then verify that the SBOM or artifact came from your pipeline and was not altered.

### What is a VEX document and why keep one next to the vulnerability register?

VEX states whether each known vulnerability actually affects your product, for example not affected, affected, fixed or under investigation. It shows customers and yourselves the honest state of each finding.

### What is security.txt and does the kit check that ours is valid?

security.txt is a small file at /.well-known/security.txt that tells researchers how to report vulnerabilities, defined in RFC 9116. The kit includes a generator and a validator against that RFC.

### What does a coordinated vulnerability disclosure policy say?

How researchers can report a vulnerability to you, what they can expect in reply and how fixes and disclosure are coordinated. The kit includes one in English and Spanish.

### How long must we provide security updates for a product under the CRA?

The CRA asks you to set and state a support period; the Commission FAQ says at least five years unless the product is expected to be in use for less. The Team kit has a statement template, and the length is decided with your lawyer.

### What is the difference between default, important and critical products in the CRA?

Most products are default; those listed in Annex III are important and those in Annex IV are critical, which changes the conformity assessment route. The kit does not classify your product; that is for you and a lawyer.

### How was the CRA kit tested before being sold?

On a fictional thermostat with 3 releases of 113 components each: 6 of 6 signatures verify, a tampered SBOM fails, and a seeded critical CVE was found only in the release that contained it. Verification criteria met: 15 of 15.

### What did the CRA reporting drill in the case study produce?

Assuming evidence of exploitation on 12 November, it produced the three drafts with their due dates: early warning 13 November, notification 15 November and, with the fix released 20 November, final report 4 December.

### Is the demo thermostat in the CRA case study a real customer product?

No. It is a fictional product built in the open PP14 kit, with a vulnerable dependency pinned on purpose to test the pipeline.

### Why does the case study leave nine dependency advisories marked under investigation?

The scanner found nine real advisories in Express and zod dependencies that nobody had triaged, so they stay visible as under investigation in VEX. That is the honest state for many small teams, and a register makes it visible.

### What is the CISA KEV catalog and why check it during a CRA drill?

It is CISA's list of vulnerabilities known to be exploited. Checking it is one quick signal; in the case study the seeded CVE was not listed, so on its own it would not trigger mandatory reporting.

### Is the CRA readiness kit open source?

The base kit is the open PP14 project and the extended templates are in a public repository under MIT; what you pay for is the packaged kit, the guide, the recorded drill and, in Team, the review call.

### How is the CRA kit delivered after payment?

Both kits are delivered as a zip file from Creem when you pay; the Team kit adds a note to book your 30-minute review call.

### Does the CRA implementation project include penetration testing or production access?

No. It excludes penetration tests and any access to production systems; work is done in your repository through pull requests you review.

### What access to our repository does the implementation project need?

An invitation with the minimum permission needed; every change arrives as a pull request your team reviews, no secrets are copied outside your systems and access is removed at the end.

### When is the CRA implementation project considered delivered?

When a test release publishes its signed and verified SBOM, the scan runs, security.txt validates against RFC 9116, and the drill has been done with your team with drafts and deadlines in place.

### How is the CRA implementation project paid?

It is a fixed price agreed before starting, 50% at the start and 50% on delivery, through Creem or bank transfer.

### Are our vulnerabilities and incidents kept confidential during the project?

Yes. Code, vulnerabilities and incidents are confidential during the contract and for 3 years after, and findings are not disclosed without your written agreement.

### Can I cancel the CRA project before work starts and get my deposit back?

Yes, under the site terms you get back what you paid minus payment processor fees if you cancel before work starts; after that, work done up to that day is charged.

### Who owns the CI workflows and documents made for our product?

Once paid in full, the deliverables made for you are yours; Jeiperd Solutions keeps its own tools and templates, and open-source code keeps its license.

### Will you say our product is CRA compliant after the implementation?

No. Nothing here states that a product complies with Regulation (EU) 2024/2847; the work prepares your reporting and vulnerability handling, and compliance decisions stay with you and your lawyer.

### Does the kit cover the EU declaration of conformity and CE marking?

No. Conformity assessment, the EU declaration and CE marking are excluded and are for you and a lawyer to handle.

### Does the kit include a deadline calculator for the 24 and 72 hour reports?

Yes, the Article 14 reporting runbook comes with drafts for the 24-hour, 72-hour and final reports and a deadline calculator.

### What is a CSIRT and which one would we report to?

A CSIRT is a national computer security incident response team. The article recommends writing down the CSIRT of your main establishment in the EU before you need it.

### Is there an article that walks through CRA reporting for a small team?

Yes, the article on CRA reporting in 24/72 hours for a 5-person dev team explains the process tested on the demo product. It is in English and is operational advice, not legal advice.

### Can the Starter kit work if our releases are built without CI?

The Starter workflow runs in GitHub Actions on every tag, so it assumes CI. The orientation tool asks whether you build in CI to suggest whether the kit or the implementation project fits better.

### Why does the implementation price range from US$2,000 to US$6,000?

The price depends on the number of products and repositories to set up; it is fixed in writing before starting.

### Do you work with teams outside the EU that sell into the EU?

Yes, the service is for small software and IoT makers that sell in the EU, wherever they are, as long as the team works in English or Spanish.

### Where are you based and when can we talk?

I'm Jeremy López of Jeiperd Solutions in the Dominican Republic (UTC-4). You can book a 15-minute call or write by email.

### Who is liable if a regulator fines us after the implementation project?

The draft contract excludes fines, penalties and authority decisions and caps total liability at the fee paid for the project. It prepares your process; it does not make your product compliant.

### Is the 30-minute review call in the Team kit available in Spanish?

Yes, the review call can be in English or Spanish.

## Buy

Secure checkout by Creem (merchant of record: it handles tax and invoices). Items marked “50% deposit” are paid twice: when we start and on delivery. Anything quoted separately is paid with a link sent with your quote.

- [CRA readiness kit · Starter · US$199](https://www.creem.io/payment/prod_2F6BJ2g55dEMsDUxiuyrdr)
- [CRA readiness kit · Team · US$499](https://www.creem.io/payment/prod_54ezsShWMKR3dpzM6lDiNM)

## Contact

[jeremy@jeiperdservices.com](mailto:jeremy@jeiperdservices.com) · [Book 15 minutes](https://cal.com/viralclip-studio/15min)
