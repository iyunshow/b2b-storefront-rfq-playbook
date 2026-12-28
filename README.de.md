# B2B-Webauftritt-Reifegrad & Mehrsprachige RFQ-Übergabestandards (`v1.0.0`)

[![Storefront & RFQ CLI CI](https://github.com/iyunshow/b2b-storefront-rfq-playbook/actions/workflows/ci.yml/badge.svg)](https://github.com/iyunshow/b2b-storefront-rfq-playbook/actions/workflows/ci.yml)
[![Release](https://img.shields.io/badge/Version-v1.0.0-0A55D6?style=flat-square)](https://github.com/iyunshow/b2b-storefront-rfq-playbook/releases)
[![Lizenz: MIT](https://img.shields.io/badge/Lizenz-MIT-071525?style=flat-square)](./LICENSE)
[![Sprachen](https://img.shields.io/badge/Sprachen-EN%20%7C%20ZH%20%7C%20Deutsch%20%7C%20ES-08AEDD?style=flat-square)](https://iyunshow.github.io/de/)

> [English](./README.md) · [简体中文](./README.zh-CN.md) · **Deutsch** · [Español](./README.es.md)

Offene, herstellerneutrale **Bewertungsstandards für industrielle B2B-Exportwebsites (6 Dimensionen, 100 Punkte), 14-Felder-RFQ-Übergabespezifikationen, Branchenfragenkataloge für 6 Fertigungssektoren, formelbasierte Excel-Vorlagen sowie abhängigkeitsfreie Offline-CLI-Werkzeuge** — gepflegt von der **YunShow Interactive Technology (Wuhan) Co., Ltd.**

In unserer praxisnahen Prüfung von 10 Exportfertigern aus 6 Industriebranchen lag der durchschnittliche Website-Reifegrad bei **56 / 100 Punkten** gegenüber einer **Käufer-Referenzlinie von 75 Punkten**. Dieses Repository liefert die vollständige Bewertungsmatrix und deterministische Prüfwerkzeuge, um Conversion-Verluste systematisch zu schließen.

---

## Schnellstart — Website-Score & RFQ-Vollständigkeit offline prüfen

Erfordert lediglich **Python 3.9+** (Standardbibliothek — keine externen Pakete, keine Netzwerkzugriffe):

```bash
# 1. 12-Punkte-Audit-JSON gegen das 100-Punkte-Raster auswerten
python3 tools/storefront_scorer.py --input examples/sample_storefront_audit.json --lang de --format markdown

# 2. Strukturierte B2B-Anfrage gegen die 14 Pflichtfelder prüfen & Übergabeprotokoll erzeugen
python3 tools/rfq_checker.py --input examples/sample_rfq.json --lang de --format markdown
python3 tools/rfq_checker.py --input examples/sample_rfq.json --lang de --format json

# 3. Vollständige Unit-Testsuite ausführen
python3 -m unittest discover -s tests -v
```

---

## Verzeichnis der Standards & Werkzeuge

| Modul | Inhalt & praktischer Nutzen | Sprachen |
|---|---|---|
| [`guides/01-storefront-12-point-audit-rubric/`](./guides/01-storefront-12-point-audit-rubric/README.de.md) | Vollständiges **12-Punkte-/100-Punkte-Bewertungsraster** über 6 Dimensionen (Vertrauen 18 · Spezifikationen 20 · Anfragehürden 16 · Mobil/Tempo 14 · Richtlinien 16 · Suche/KI 16) inkl. 56/100-Feldvergleich | DE · EN · ZH · ES |
| [`guides/02-rfq-handover-standard/`](./guides/02-rfq-handover-standard/README.de.md) | **14 Pflichtfelder für industrielle RFQs** mit sauberer Trennung von bestätigten Fakten, offenen Rückfragen und freigabepflichtigen Konditionen | DE · EN · ZH · ES |
| [`guides/03-vertical-qualification-questions/`](./guides/03-vertical-qualification-questions/README.de.md) | Qualifizierungsfragen für **6 Fertigungsbranchen**: CNC & Maschinenbau, Batteriespeicher (BESS), Armaturen & Verbindungselemente, Medizintechnik/IVD, Verpackung und Automobilzulieferung | DE · EN · ZH · ES |
| [`templates/`](./templates/) | Formelbasierte 3-Blatt-Arbeitsmappen (`b2b-rfq-handover-workbook-{de,en,zh-CN,es}.xlsx`) inkl. automatischem Vollständigkeitsgrad & 8 Kalkulationsfehlern | DE · EN · ZH · ES |
| [`tools/storefront_scorer.py`](./tools/storefront_scorer.py) | Abhängigkeitsfreies 100-Punkte-Auswertungs-CLI mit Priorisierung der schwächsten Dimensionen | Python 3 CLI |
| [`tools/rfq_checker.py`](./tools/rfq_checker.py) | Deterministisches RFQ-Vollständigkeits-CLI für einseitige Übergabeprotokolle in 4 Sprachen | Python 3 CLI |

---

## Interaktive Werkzeuge & Begleit-Repositories

- **Interaktiver 12-Punkte-Reifegradrechner (Deutsch)**: [iyunshow.github.io/de/](https://iyunshow.github.io/de/)
- **Kostenfreier Website-Selbsttest (EN)**: [global.iyunshow.com/audit/self-check/](https://global.iyunshow.com/audit/self-check/)
- **Globaler Beschaffungsbenchmark Q4 2026 (`N = 753`)**: [`iyunshow/yunshow-export-toolkit`](https://github.com/iyunshow/yunshow-export-toolkit)
- **China-Sourcing-Leitfäden & EU-Compliance 2027**: [`iyunshow/china-sourcing-playbooks`](https://github.com/iyunshow/china-sourcing-playbooks)

---

## Lizenz & Abgrenzung

Freigegeben unter der [MIT-Lizenz](./LICENSE) (Zitierdaten in [`CITATION.cff`](./CITATION.cff)). Sämtliche Offline-CLIs arbeiten auf Basis allgemeiner, transparenter Prüflisten ohne proprietären Produktivcode, ohne API-Aufrufe und ohne Kundendaten.

Powered by YunShow Interactive · Strukturierte mehrsprachige 24/7-Anfragequalifizierung für Ihre B2B-Website: https://convert.iyunshow.com/
