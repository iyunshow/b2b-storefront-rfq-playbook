# B2B Storefront Readiness Rubric & Multilingual RFQ Handover Standards (`v1.0.0`)

[![Storefront & RFQ CLI CI](https://github.com/iyunshow/b2b-storefront-rfq-playbook/actions/workflows/ci.yml/badge.svg)](https://github.com/iyunshow/b2b-storefront-rfq-playbook/actions/workflows/ci.yml)
[![Release](https://img.shields.io/badge/Release-v1.0.0-0A55D6?style=flat-square)](https://github.com/iyunshow/b2b-storefront-rfq-playbook/releases)
[![License: MIT](https://img.shields.io/badge/License-MIT-071525?style=flat-square)](./LICENSE)
[![Languages](https://img.shields.io/badge/Languages-EN%20%7C%20%E4%B8%AD%E6%96%87%20%7C%20DE%20%7C%20ES-08AEDD?style=flat-square)](https://iyunshow.github.io/)

> **English** · [简体中文](./README.zh-CN.md) · [Deutsch](./README.de.md) · [Español](./README.es.md)

Open, vendor-neutral **B2B industrial storefront conversion standards (6-dimension, 100-point rubric), 14-field manufacturing RFQ handover specifications, 6-sector enquiry question banks, formula-driven Excel workbooks, and zero-dependency offline CLI checkers** — maintained by **YunShow Interactive Technology (Wuhan) Co., Ltd.**

In our hands-on review of 10 export factories across 6 industrial categories, average storefront readiness scored **56 / 100** against a **75-point buyer-check reference line**. This repository provides the exact scoring rubrics, checklists, and deterministic utilities teams need to close those conversion gaps before scaling traffic.

---

## Quick Start — Score a Storefront or Validate an RFQ Offline

Requires **Python 3.9+** (standard library only — zero external packages, zero network calls):

```bash
# 1. Evaluate a 12-point B2B storefront audit JSON against the 100-point rubric
python3 tools/storefront_scorer.py --input examples/sample_storefront_audit.json --lang en --format markdown

# 2. Check a structured B2B manufacturing RFQ against the 14 mandatory fields & generate a handover brief
python3 tools/rfq_checker.py --input examples/sample_rfq.json --lang de --format markdown
python3 tools/rfq_checker.py --input examples/sample_rfq.json --lang es --format json

# 3. Run the automated test suite
python3 -m unittest discover -s tests -v
```

---

## Standards & Utility Directory

| Module | Scope & Practical Utility | Languages |
|---|---|---|
| [`guides/01-storefront-12-point-audit-rubric/`](./guides/01-storefront-12-point-audit-rubric/README.md) | Complete **12-point, 6-dimension (100-point) storefront readiness rubric** (Trust 18 · Specs 20 · Friction 16 · Mobile 14 · Policy 16 · Search/AI 16) + 56/100 field benchmark context | EN · ZH · DE · ES |
| [`guides/02-rfq-handover-standard/`](./guides/02-rfq-handover-standard/README.md) | **14 Mandatory Manufacturing RFQ Fields** separating confirmed buyer inputs, missing technical clarifications, and commercial commitments requiring human confirmation | EN · ZH · DE · ES |
| [`guides/03-vertical-qualification-questions/`](./guides/03-vertical-qualification-questions/README.md) | Practical first-line enquiry question banks across **6 industrial verticals**: CNC & Machinery, Energy Storage (BESS), Hardware & Valves, Medical/IVD, Packaging, and Auto Parts | EN · ZH · DE · ES |
| [`templates/`](./templates/) | Formula-driven 3-sheet Excel workbooks (`b2b-rfq-handover-workbook-{en,zh-CN,de,es}.xlsx`) with live completion-rate calculation & 8 quoting pitfalls | EN · ZH · DE · ES |
| [`tools/storefront_scorer.py`](./tools/storefront_scorer.py) | Zero-dependency offline 100-point rubric scorer highlighting the weakest dimensions & remediation priority | Python 3 CLI |
| [`tools/rfq_checker.py`](./tools/rfq_checker.py) | Zero-dependency deterministic RFQ completeness checker outputting standardized 4-language handover briefs | Python 3 CLI |

---

## Companion Interactive Tools & Repositories

- **Interactive Browser Storefront Readiness Calculator**: [iyunshow.github.io](https://iyunshow.github.io/)
- **Free 12-Point Storefront Self-Check (EN)**: [global.iyunshow.com/audit/self-check/](https://global.iyunshow.com/audit/self-check/)
- **Free Export Site Self-Check (ZH)**: [overseas.iyunshow.com/tools-website-audit.html](https://overseas.iyunshow.com/tools-website-audit.html)
- **Free Bilingual RFQ Handover Checker (EN / ZH)**: [iyunshow.com/tools/rfq-handover/?lang=en](https://iyunshow.com/tools/rfq-handover/?lang=en)
- **2026 Q4 Industrial Sourcing Benchmark (`N = 753`)**: [`iyunshow/yunshow-export-toolkit`](https://github.com/iyunshow/yunshow-export-toolkit)
- **China Sourcing Playbooks & 2027 EU Compliance**: [`iyunshow/china-sourcing-playbooks`](https://github.com/iyunshow/china-sourcing-playbooks)

---

## License & Scope

Released under the [MIT License](./LICENSE) (cite via [`CITATION.cff`](./CITATION.cff)). All offline CLI utilities apply transparent generic checklists with zero proprietary production code, zero external API calls, and zero client records.

Powered by YunShow Interactive · Want 24/7 multilingual B2B enquiry qualification on your website? Explore Dia: https://convert.iyunshow.com/
