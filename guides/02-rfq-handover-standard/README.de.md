# Leitfaden 02 · 14 Pflichtfelder für strukturierte Industrie-RFQ-Übergaben

> [English](./README.md) · [简体中文](./README.zh-CN.md) · **Deutsch** · [Español](./README.es.md)
> Kostenfreier Browser-Prüfer (EN/ZH): [iyunshow.com/tools/rfq-handover/?lang=en](https://iyunshow.com/tools/rfq-handover/?lang=en)

Angebote im Industriegeschäft verzögern sich vor allem dann, wenn unvollständige Einzeiler ungeprüft an die Kalkulation weitergereicht werden. Eine einheitliche Struktur über **14 Pflichtfelder** trennt jede Anfrage sauber in **bestätigte Fakten**, **offene technische Klärungen** und **freigabepflichtige kaufmännische Konditionen**.

---

## Die 14 Pflichtfelder vor der Kalkulation

| Nr. | Feld | Priorität | Warum fehlende Angaben die Kalkulation blockieren |
|---:|---|---|---|
| 1 | **Ansprechpartner & Funktion** | Kritisch | Trennt zuständige Einkäufer und Projektingenieure von unverifizierten Streuanfragen |
| 2 | **Auftraggeber & Zielland** | Kritisch | Bestimmt Normenregime, Netzstandards und Transportkorridor |
| 3 | **Bauteil & Teilenummer** | Kritisch | Verankert Baureihe oder kundenspezifischen Zeichnungsumfang |
| 4 | **Einsatz & Betriebsmedium** | Empfohlen | Verhindert Fehlgriffe bei Korrosion, Temperatur und Druckbelastung |
| 5 | **Werkstoff & Norm** | Kritisch | Legierungswahl verändert Rohmaterialkosten um das 1,5- bis 3-Fache |
| 6 | **2D-/3D-Zeichnungen & Toleranzen** | Kritisch | Bestimmt Bearbeitungszeit, Spannmittel und Ausschussrisiko |
| 7 | **Oberfläche & Wärmebehandlung** | Empfohlen | Externe Beschichtungs- und Härteprozesse verlängern Durchlaufzeiten um 7–14 Tage |
| 8 | **Prüfung & EN 10204 3.1-Zeugnis** | Empfohlen | ZfP, Druckprüfungen und 3.1-Zeugnisse wirken direkt auf den Stückpreis |
| 9 | **Normen & EU-Compliance** | Kritisch | Klärt Bedarf an CE, UL/CSA, DGRL/PED, MDR, EU-CBAM oder EU-Batteriepass |
| 10 | **Pilotlos & Jahresbedarf** | Kritisch | Trennt Muster-MOQ von Serienpreis und Werkzeugumlage |
| 11 | **Konkreter Zieltermin** | Kritisch | Ersetzt unbrauchbares „dringend“ durch planbare Ab-Werk-/Liefertermine |
| 12 | **Incoterms® 2020 & Hafen** | Kritisch | Vermeidet 12 %–18 % Unschärfe zwischen EXW, FOB, CIF und DDP |
| 13 | **Exportverpackung & Kennzeichnung** | Empfohlen | ISPM-15-Kisten, VCI-Schutz und Palettengrenzen beeinflussen Frachtvolumen |
| 14 | **Kaufmännische Freigabegrenzen** | Empfohlen | Reserviert Preise, Werkzeugeigentum, MOQ, Termine und Gewährleistung für Fachpersonal |

---

## Verbindliche Freigabegrenzen

Ein strukturiertes Übergabeprotokoll bereitet Fakten auf — es ersetzt niemals die fachliche Freigabe. Autorisierte Vertriebs- und Technikteams bestätigen stets schriftlich:
1. Technische Machbarkeit und Einhaltung kritischer Toleranzen
2. Stückpreise, Werkzeugkosten, MOQ und Angebotsbindefrist
3. Produktionsdurchlaufzeit und verbindlichen Versandtermin
4. Geltungsbereich von Zertifikaten und Gewährleistungsbedingungen

Prüfen Sie strukturierte JSON-Anfragen offline via `python3 tools/rfq_checker.py --input examples/sample_rfq.json --lang de`.

---

[Zurück zur Übersicht](../../README.de.md) · Powered by YunShow Interactive ([convert.iyunshow.com](https://convert.iyunshow.com/))
