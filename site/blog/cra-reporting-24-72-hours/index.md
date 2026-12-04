---
title: "CRA reporting in 24/72 hours for a 5-person dev team"
description: "How a small dev team can meet the CRA 24-hour and 72-hour reporting deadlines: process, a tested drill and limits."
url: "https://n17-servicio-kit-cra.vercel.app/blog/cra-reporting-24-72-hours/"
lang: "en"
updated: "2026-12-04"
---

# CRA reporting in 24/72 hours for a 5-person dev team

Since 11 September 2026, manufacturers that sell products with digital elements in the EU must report actively exploited vulnerabilities and severe incidents through ENISA's Single Reporting Platform: an early warning within 24 hours, a notification within 72 hours, and a final report later. This applies to products already on the market too (Article 69(3) of the Cyber Resilience Act, as the Commission FAQ explains). Everything else in the CRA applies from 11 December 2027. So reporting is live, and the rest is preparation.

For a team of five, the hard part is not the form. It is answering three questions fast, at 2 a.m., on a weekend: **are we affected, which releases, and is it actually being exploited?** This article is the process I tested on a demo product. It is operational advice, not legal advice.

## The clock starts when you "become aware"

The Commission page on reporting is short: early warning within 24 hours of becoming aware, notification within 72 hours, and a final report no later than 14 days after a corrective measure is available (for a vulnerability) or within a month of the 72-hour notification (for a severe incident). Sources: [https://digital-strategy.ec.europa.eu/en/policies/cra-reporting](https://digital-strategy.ec.europa.eu/en/policies/cra-reporting) and the Commission FAQ [https://ec.europa.eu/newsroom/dae/redirection/document/122331](https://ec.europa.eu/newsroom/dae/redirection/document/122331).

Two details matter for small teams:

- A vulnerability is "actively exploited" when there is reliable evidence that a malicious actor used it. A scanner finding is not that. A researcher's good-faith report with no sign of exploitation is not that either, according to the FAQ. You still fix it; you do not have to notify it. - According to the Commission summary, micro and small enterprises cannot be fined for missing the 24-hour early warning. The other deadlines still apply.

## What a 5-person team needs before the bad night

- **A signed SBOM for every release.** When an advisory lands, "which of our versions ship PyYAML 5.3.1?" should be a search, not an archaeology project. Syft generates CycloneDX and SPDX in CI; cosign signs them.
- **A scanner that runs on the SBOM**, so a new advisory against an old release shows up without rebuilding it.
- **A front door.** A `security.txt` (RFC 9116) and a coordinated disclosure policy, so reports reach someone.
- **One owner and one deputy** with access to the reporting platform, and the CSIRT of your main establishment written down.
- **Three pre-filled drafts** (24 h, 72 h, final), so the night is spent on facts, not formatting.

## The drill I ran

In the open-source kit ([https://pp14-kit-cra.vercel.app/](https://pp14-kit-cra.vercel.app/)) I built three releases of a fictional thermostat. In v1.1.0 I pinned PyYAML 5.3.1 on purpose. The pipeline produced:

- 113 components per release, CycloneDX and SPDX SBOMs, six signatures that verify, and a tampered SBOM that does not. - The seeded CVE-2020-14343 (Critical) found **only** in v1.1.0 and gone in v1.2.0. - A check against the CISA Known Exploited Vulnerabilities catalog: not listed. In real life that finding alone would not trigger mandatory reporting. - As a drill, assuming a customer brings evidence of exploitation on 12 Nov at 09:00 UTC: early warning due 13 Nov 09:00, notification due 15 Nov 09:00, and, with the fix released on 20 Nov, the final report due 4 Dec 10:00.

The scanner also found nine real advisories in Express and zod dependencies across all three releases. I left them visible and marked them "under investigation" in VEX, because nobody triaged them. That is the honest state for most small teams, and the point of a register is to make it visible.

## What the kit cannot do

It does not decide whether your product is "important" or "critical" under Annexes III and IV, does not do your risk assessment or conformity assessment, and does not make you compliant. Those need you and a lawyer. What it does is make the reporting night boring.

If you want it wired into your CI with a drill on your own product, that is the implementation service: [https://n17-servicio-kit-cra.vercel.app/cra-readiness/](https://n17-servicio-kit-cra.vercel.app/cra-readiness/) — Jeremy López, jeremy@jeiperdservices.com

[Back to CRA readiness](https://n17-servicio-kit-cra.vercel.app/cra-readiness/) · [Volver a preparación CRA](https://n17-servicio-kit-cra.vercel.app/es/cra/)
