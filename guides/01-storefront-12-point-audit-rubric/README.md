# Guide 01 · 12-Point, 6-Dimension (100-Point) B2B Storefront Readiness Rubric

> **English** · [简体中文](./README.zh-CN.md) · [Deutsch](./README.de.md) · [Español](./README.es.md)
> Free interactive browser self-check: [global.iyunshow.com/audit/self-check/](https://global.iyunshow.com/audit/self-check/)

Traffic and outbound outreach are expensive. In our hands-on review of **10 export factories across 6 industrial categories**, average storefront readiness scored **56 / 100** against a **75-point buyer-check reference line** — meaning buyers silently exited before ever submitting an RFQ.

---

## Scoring Matrix (100 Points Across 6 Dimensions)

| # | Dimension | Max Pts | Evidence Check A | Evidence Check B |
|---:|---|---:|---|---|
| 1 | **Trust & Identity** | **18** | Full legal entity name, real plant/office address, and corporate domain email visible on About & Footer (`9 pts`) | Real production floor, CNC/forming machines, testing/metrology labs, and export crating photos (`9 pts`) |
| 2 | **Catalog & Engineering Specs** | **20** | Idiomatic engineering parameters: exact material grades, tolerances, and operating ranges (`10 pts`) | Direct downloadable technical datasheets (PDF) without opaque contact walls (`10 pts`) |
| 3 | **Enquiry & RFQ Friction** | **16** | Core RFQ form limited to ≤6 required fields with spec/drawing note support (`8 pts`) | Structured cross-timezone enquiry guidance clarifying specs before sales handoff (`8 pts`) |
| 4 | **Mobile & Speed Hygiene** | **14** | Clean 390 px mobile layout with zero horizontal overflow or clipped buttons (`7 pts`) | Fast target-market page loads, valid TLS, and zero broken product images (`7 pts`) |
| 5 | **Policy & Compliance Clarity** | **16** | Valid certifications (CE, ISO 9001, UL/CSA, PED, EN 10204 3.1, FDA) displayed alongside matching lines (`8 pts`) | Transparent MOQ logic, sample lead-time framework, and out-of-scope boundaries (`8 pts`) |
| 6 | **Search & AI Discoverability** | **16** | Unique `<title>`, meta descriptions, canonical URLs, and current `sitemap.xml` (`8 pts`) | Valid SPF, DKIM, and DMARC records protecting outbound reply inbox placement (`8 pts`) |

---

## Interpreting Your Score

- **75–100 (Buyer-Ready)**: Storefront clears international procurement first-pass due diligence; ready to scale outreach and paid traffic.
- **56–74 (Below Buyer Threshold)**: Structural friction causes quiet abandonment on high-value industrial enquiries. Remediate the two lowest dimensions first.
- **< 56 (High Conversion Leakage)**: Do not scale ad spend or outbound volume until legal identity, engineering datasheets, and RFQ friction are fixed.

Run the offline CLI (`tools/storefront_scorer.py`) or use the interactive calculator at [iyunshow.github.io](https://iyunshow.github.io/).

---

[Back to Repository Overview](../../README.md) · Powered by YunShow Interactive ([global.iyunshow.com/audit/](https://global.iyunshow.com/audit/))
