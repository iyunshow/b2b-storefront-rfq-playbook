#!/usr/bin/env python3
"""Zero-dependency deterministic B2B manufacturing RFQ completeness checker.

Evaluates a structured synthetic RFQ JSON object against the 14 standard
commercial/engineering handover fields and produces a clean multilingual
handover brief (EN / ZH / DE / ES) separating confirmed buyer inputs, missing
gaps, and human-only commercial confirmation boundaries.

Standard library only (Python 3.9+). Zero external API calls.
"""

from __future__ import annotations

import argparse
import json
import re
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

FIELDS = [
    ("contact_person", True, {"en": "Contact Person & Role", "zh": "联系人与职务", "de": "Ansprechpartner & Funktion", "es": "Contacto y Cargo"}),
    ("buyer_company", True, {"en": "Buyer Company & Country", "zh": "买方企业与国别", "de": "Auftraggeber & Zielland", "es": "Empresa Compradora y País"}),
    ("product_model", True, {"en": "Product & Model Reference", "zh": "产品与型号", "de": "Bauteil & Teilenummer", "es": "Producto y Referencia"}),
    ("application_medium", False, {"en": "Application & Operating Medium", "zh": "工况与接触介质", "de": "Einsatz & Medium", "es": "Aplicación y Fluido"}),
    ("material_grade", True, {"en": "Material Grade & Standard", "zh": "材质牌号与标准", "de": "Werkstoff & Norm", "es": "Material y Norma"}),
    ("drawings_tolerances", True, {"en": "2D/3D Drawings & Tolerances", "zh": "图纸与关键公差", "de": "Zeichnungen & Toleranzen", "es": "Planos y Tolerancias"}),
    ("surface_heat_treatment", False, {"en": "Surface & Heat Treatment", "zh": "表面与热处理", "de": "Oberfläche & Wärmebehandlung", "es": "Acabado y Tratamiento"}),
    ("testing_inspection", False, {"en": "Testing & EN 10204 3.1 MTC", "zh": "检测与 3.1 材质单", "de": "Prüfung & 3.1-Zeugnis", "es": "Pruebas y Certificado 3.1"}),
    ("compliance_standards", True, {"en": "Compliance & Certification Gates", "zh": "合规与认证门槛", "de": "Normen & EU-Compliance", "es": "Cumplimiento Normativo"}),
    ("order_annual_volume", True, {"en": "Pilot & Annual Volume", "zh": "试单与年采购量", "de": "Losgröße & Jahresbedarf", "es": "Volumen Piloto y Anual"}),
    ("target_delivery_window", True, {"en": "Concrete Target Delivery Date", "zh": "目标交期窗口", "de": "Konkreter Zieltermin", "es": "Fecha Objetivo de Entrega"}),
    ("incoterms_destination", True, {"en": "Incoterms 2020 & Named Port", "zh": "贸易术语与具名港口", "de": "Incoterms 2020 & Hafen", "es": "Incoterms 2020 y Puerto"}),
    ("packaging_labeling", False, {"en": "Export Packaging & Labeling", "zh": "出口包装与唛头", "de": "Exportverpackung & Kennzeichnung", "es": "Embalaje y Etiquetado"}),
    ("commercial_boundaries", False, {"en": "Tooling / Payment Expectations", "zh": "模具归属与商务边界", "de": "Werkzeug- & Zahlungsrahmen", "es": "Herramental y Condiciones"}),
]

VAGUE_TIMELINE_RE = re.compile(
    r"^(?:asap|urgent|soon|immediately|rush|dringend|sofort|urgente|inmediato|尽快|越快越好|加急)"
    r"(?:[\s,!\-/:]*(?:please|delivery|shipment|needed|as\s+possible|发货|交货|出货|安排|bitte|lieferung|por\s+favor|entrega))*[\s!\.]*$",
    re.I,
)
CONCRETE_DATE_RE = re.compile(r"\b(?:20\d{2}[-/.]\d{1,2}(?:[-/.]\d{1,2})?|Q[1-4]\s*20\d{2}|(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\s+\d{1,2}|\d{1,2}\s*(?:weeks?|days?|周|天|Wochen|Tage|semanas|días))\b", re.I)
BARE_INCOTERM_RE = re.compile(
    r"^(?:fob|cif|exw|fca|ddp|dap|cfr|cpt|cip)(?:[\s,\-/:]*(?:china|prc|port|tbd|to\s+be\s+confirmed|incoterms(?:\s*®?\s*2020)?|中国|待定|\(tbd\)))*$",
    re.I,
)

LABELS = {
    "en": {
        "title": "B2B Manufacturing RFQ Handover Brief",
        "score": "Completeness Score",
        "readiness": "Quoting Readiness",
        "ready": "Ready for Engineering Costing",
        "clarify": "Clarification Required Before Quoting",
        "confirmed": "Confirmed Buyer Inputs",
        "missing_critical": "Missing Critical Fields (Blocks Quoting)",
        "missing_optional": "Additional Clarifications (Recommended)",
        "warnings": "Specification Warnings",
        "human_gate": "Human-Only Confirmation Boundaries",
        "human_items": [
            "Engineering feasibility & tolerance verification",
            "Unit pricing, tooling fee, MOQ & quote validity",
            "Production lead time & shipping schedule",
            "Certification scope & warranty terms",
        ],
        "warn_vague_date": "Target delivery window uses a non-actionable urgency phrase instead of a concrete date.",
        "warn_bare_incoterm": "Incoterm omits a named port, terminal, or destination city.",
    },
    "zh": {
        "title": "制造业 B2B 询盘一页式交接单",
        "score": "信息齐套度",
        "readiness": "报价就绪状态",
        "ready": "关键要素齐备，可转工程核价",
        "clarify": "存在阻断项，建议先书面补齐再报价",
        "confirmed": "客户已明确项",
        "missing_critical": "阻断报价的缺失关键项",
        "missing_optional": "建议同步补问的细化项",
        "warnings": "口径风险提醒",
        "human_gate": "必须人工书面确认的商业边界",
        "human_items": [
            "技术可行性与关键公差能力复核",
            "单价、模具费、起订量（MOQ）与报价有效期",
            "排产周期与实际船期安排",
            "认证覆盖范围与质保条款",
        ],
        "warn_vague_date": "目标交期仅写了「尽快/Urgent」类模糊词，无法排产或核算运价。",
        "warn_bare_incoterm": "贸易术语未附带具名港口或目的城市。",
    },
    "de": {
        "title": "Einseitiges B2B-RFQ-Übergabeprotokoll",
        "score": "Vollständigkeitsgrad",
        "readiness": "Kalkulationsstatus",
        "ready": "Vollständig für technische Kalkulation",
        "clarify": "Rückfrage vor Angebotskalkulation erforderlich",
        "confirmed": "Bestätigte Käuferangaben",
        "missing_critical": "Fehlende Pflichtangaben (Kalkulationsblocker)",
        "missing_optional": "Empfohlene Zusatzklärungen",
        "warnings": "Spezifikationshinweise",
        "human_gate": "Kaufmännische & Technische Freigabegrenzen (nur Fachpersonal)",
        "human_items": [
            "Technische Machbarkeit und Toleranzprüfung",
            "Stückpreis, Werkzeugkosten, MOQ und Bindefrist",
            "Fertigungsdurchlaufzeit und Versandtermin",
            "Zertifikatsumfang und Gewährleistungsklauseln",
        ],
        "warn_vague_date": "Zieltermin enthält nur pauschale Dringlichkeit statt eines konkreten Datums.",
        "warn_bare_incoterm": "Incoterm-Klausel nennt keinen konkreten Hafen oder Bestimmungsort.",
    },
    "es": {
        "title": "Resumen Ejecutivo de Traspaso RFQ Industrial",
        "score": "Índice de Completitud",
        "readiness": "Estado para Cotización",
        "ready": "Listo para Costeo de Ingeniería",
        "clarify": "Requiere Aclaración Antes de Cotizar",
        "confirmed": "Hechos Confirmados por el Comprador",
        "missing_critical": "Campos Críticos Faltantes (Bloquean Cotización)",
        "missing_optional": "Aclaraciones Adicionales Recomendadas",
        "warnings": "Alertas de Especificación",
        "human_gate": "Límites Comerciales Sujetos a Confirmación Humana",
        "human_items": [
            "Viabilidad técnica y verificación de tolerancias",
            "Precio unitario, herramental, MOQ y validez de oferta",
            "Plazo de fabricación y ventana de embarque",
            "Alcance de certificaciones y condiciones de garantía",
        ],
        "warn_vague_date": "La ventana de entrega utiliza una expresión vaga en lugar de una fecha concreta.",
        "warn_bare_incoterm": "La regla Incoterms omite el puerto o ciudad nombrada.",
    },
}


@dataclass(frozen=True)
class RfqAssessment:
    confirmed_count: int
    total_fields: int
    completeness_pct: float
    critical_missing_count: int
    quoting_ready: bool
    confirmed: dict[str, str]
    missing_critical: list[str]
    missing_optional: list[str]
    warnings: list[str]


def _format_value(raw: Any) -> str:
    if raw is None:
        return ""
    if isinstance(raw, bool):
        return "true" if raw else "false"
    if isinstance(raw, (int, float)):
        return str(raw)
    if isinstance(raw, (list, dict)):
        return json.dumps(raw, ensure_ascii=False)
    return str(raw).strip()


def evaluate_rfq(payload: dict[str, Any], lang: str = "en") -> RfqAssessment:
    confirmed: dict[str, str] = {}
    missing_critical: list[str] = []
    missing_optional: list[str] = []
    warnings: list[str] = []
    lbl = LABELS[lang]

    for key, is_critical, name_map in FIELDS:
        val = _format_value(payload.get(key))
        label = name_map[lang]
        if val:
            confirmed[label] = val
        elif is_critical:
            missing_critical.append(label)
        else:
            missing_optional.append(label)

    delivery = _format_value(payload.get("target_delivery_window"))
    if delivery and not CONCRETE_DATE_RE.search(delivery) and VAGUE_TIMELINE_RE.match(delivery):
        warnings.append(lbl["warn_vague_date"])

    incoterm = _format_value(payload.get("incoterms_destination"))
    if incoterm and BARE_INCOTERM_RE.match(incoterm):
        warnings.append(lbl["warn_bare_incoterm"])

    total = len(FIELDS)
    pct = round(len(confirmed) / total * 100.0, 1)
    ready = len(missing_critical) == 0 and len(warnings) == 0

    return RfqAssessment(
        confirmed_count=len(confirmed),
        total_fields=total,
        completeness_pct=pct,
        critical_missing_count=len(missing_critical),
        quoting_ready=ready,
        confirmed=confirmed,
        missing_critical=missing_critical,
        missing_optional=missing_optional,
        warnings=warnings,
    )


def render_assessment(result: RfqAssessment, fmt: str = "markdown", lang: str = "en") -> str:
    if fmt == "json":
        return json.dumps(asdict(result), ensure_ascii=False, indent=2)

    lbl = LABELS[lang]
    status_text = lbl["ready"] if result.quoting_ready else lbl["clarify"]
    lines = [
        f"# {lbl['title']}",
        "",
        f"- **{lbl['score']}**: {result.confirmed_count} / {result.total_fields} ({result.completeness_pct}%)",
        f"- **{lbl['readiness']}**: {status_text}",
        "",
        f"## {lbl['confirmed']}",
    ]
    for k, v in result.confirmed.items():
        lines.append(f"- **{k}**: {v}")

    if result.missing_critical:
        lines.extend(["", f"## {lbl['missing_critical']}"])
        for item in result.missing_critical:
            lines.append(f"- [ ] {item}")

    if result.missing_optional:
        lines.extend(["", f"## {lbl['missing_optional']}"])
        for item in result.missing_optional:
            lines.append(f"- [ ] {item}")

    if result.warnings:
        lines.extend(["", f"## {lbl['warnings']}"])
        for w in result.warnings:
            lines.append(f"- {w}")

    lines.extend(["", f"## {lbl['human_gate']}"])
    for item in lbl["human_items"]:
        lines.append(f"- {item}")

    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate B2B manufacturing RFQ completeness offline.")
    parser.add_argument("--input", required=True, help="Path to structured RFQ JSON file.")
    parser.add_argument("--lang", default="en", choices=["en", "zh", "de", "es"])
    parser.add_argument("--format", default="markdown", choices=["markdown", "json"])
    args = parser.parse_args(argv)
    payload = json.loads(Path(args.input).read_text(encoding="utf-8"))
    result = evaluate_rfq(payload, lang=args.lang)
    print(render_assessment(result, fmt=args.format, lang=args.lang))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
