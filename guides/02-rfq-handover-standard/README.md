# Guide 02 · 14 Mandatory Manufacturing RFQ Handover Fields

> **English** · [简体中文](./README.zh-CN.md) · [Deutsch](./README.de.md) · [Español](./README.es.md)
> Free interactive bilingual checker: [iyunshow.com/tools/rfq-handover/?lang=en](https://iyunshow.com/tools/rfq-handover/?lang=en)

Industrial quotes stall when sales teams forward vague one-line messages to engineering. Standardizing incoming enquiries across **14 explicit fields** splits every thread into three clean buckets: **Buyer-Stated Facts**, **Missing Technical Clarifications**, and **Human-Confirmed Commercial Terms**.

---

## The 14 Mandatory Fields

| # | Field | Priority | Why Missing It Delays or Distorts Quoting |
|---:|---|---|---|
| 1 | **Contact Person & Role** | Critical | Distinguishes decision-makers and project engineers from unverified scrapers |
| 2 | **Buyer Company & Country** | Critical | Sets regulatory regime, voltage/standards, and shipping corridor |
| 3 | **Product & Model Reference** | Critical | Anchors BOM family or custom drawing scope |
| 4 | **Application & Operating Medium** | Recommended | Prevents material-compatibility failures (corrosion, thermal cycling, pressure) |
| 5 | **Material Grade & Standard** | Critical | Alloy grade shifts raw material cost by 1.5x–3x (`304` vs. `316L` vs. duplex) |
| 6 | **2D/3D Drawings & Tolerances** | Critical | Determines CNC cycle time, fixture design, and scrap rate |
| 7 | **Surface & Heat Treatment** | Recommended | Sub-tier plating, anodizing, or heat treatment adds 7–14 days lead time |
| 8 | **Testing & EN 10204 3.1 MTC** | Recommended | Lab NDT, hydrostatic tests, and 3.1 certificates carry direct unit-cost impact |
| 9 | **Compliance & Certification Gates** | Critical | Confirms eligibility for CE, UL/CSA, PED, FDA/MDR, EU CBAM, or Battery Passport |
| 10 | **Pilot & Annual Volume** | Critical | Separates trial MOQ economics from annual pricing and tooling amortization |
| 11 | **Concrete Target Delivery Date** | Critical | Replaces non-actionable "urgent/ASAP" with schedulable ex-works/arrival dates |
| 12 | **Incoterms® 2020 & Named Port** | Critical | Eliminates 12%–18% landed-cost ambiguity across EXW/FOB/CIF/DDP |
| 13 | **Export Packaging & Labeling** | Recommended | ISPM-15 crating, VCI anti-rust protection, and pallet limits affect freight cube |
| 14 | **Human-Confirmed Commercial Boundaries** | Recommended | Reserves unit pricing, tooling ownership, MOQ, lead time, and warranty for authorized staff |

---

## Human-Only Commercial Boundaries

Automated intake and handover sheets prepare facts — they never commit binding offers. Qualified sales and engineering staff always confirm:
1. Technical feasibility and dimensional tolerance capability
2. Unit pricing, tooling fees, MOQ, and quotation validity period
3. Production lead time and confirmed vessel/air schedule
4. Certification coverage scope and warranty terms

Validate any structured JSON locally via `python3 tools/rfq_checker.py --input examples/sample_rfq.json --lang en`.

---

[Back to Repository Overview](../../README.md) · Powered by YunShow Interactive ([convert.iyunshow.com](https://convert.iyunshow.com/))
