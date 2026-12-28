#!/usr/bin/env python3
"""Zero-dependency 12-point, 6-dimension (100-point) B2B storefront readiness scorer.

Scores a public export storefront audit JSON against the 6-dimension rubric
(100 points total), compares against the 56-point factory field average and
75-point buyer-check reference line, and ranks priority fixes in EN / ZH / DE / ES.
"""

from __future__ import annotations

import argparse
import json
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

RUBRIC = [
    ("trust_identity", 18, ["legal_entity_domain_email", "real_factory_metrology_proof"], {"en": "Trust & Identity", "zh": "信任与主体凭证", "de": "Vertrauen & Unternehmensidentität", "es": "Confianza e Identidad"}),
    ("catalog_specs", 20, ["exact_grades_tolerances", "downloadable_datasheets"], {"en": "Catalog & Engineering Specs", "zh": "产品目录与工程参数", "de": "Katalog & Technische Daten", "es": "Catálogo y Especificaciones"}),
    ("enquiry_friction", 16, ["concise_rfq_form_max6", "cross_timezone_clarification"], {"en": "Enquiry & RFQ Friction", "zh": "询盘与转化摩擦", "de": "Anfrageführung & RFQ-Hürden", "es": "Fricción en Consultas RFQ"}),
    ("mobile_speed", 14, ["mobile_390px_clean", "fast_load_zero_broken_media"], {"en": "Mobile & Speed Hygiene", "zh": "移动端与加载性能", "de": "Mobilnutzung & Ladezeit", "es": "Experiencia Móvil y Velocidad"}),
    ("policy_compliance", 16, ["verified_certifications_visible", "clear_moq_scope_boundaries"], {"en": "Policy & Compliance Clarity", "zh": "认证合规与服务边界", "de": "Normen, Zertifikate & Grenzen", "es": "Políticas y Cumplimiento"}),
    ("search_ai_discovery", 16, ["unique_titles_canonical_sitemap", "spf_dkim_dmarc_deliverability"], {"en": "Search & AI Discoverability", "zh": "搜索收录与发信基础", "de": "Auffindbarkeit & Zustellbarkeit", "es": "Visibilidad Web y Correo"}),
]

BANDS = {
    "strong": {"en": "Buyer-Ready (>= 75)", "zh": "达标可放量（≥ 75 分）", "de": "Einkaufsbereit (>= 75)", "es": "Apto para Compradores (>= 75)"},
    "moderate": {"en": "Below Buyer Threshold (56–74)", "zh": "低于买方回查线（56–74 分）", "de": "Unter Käufer-Referenzlinie (56–74)", "es": "Bajo Umbral de Comprador (56–74)"},
    "critical": {"en": "High Conversion Leakage (< 56)", "zh": "高流失风险（< 56 分）", "de": "Hoher Conversion-Verlust (< 56)", "es": "Alta Fuga de Conversión (< 56)"},
}

UI = {
    "en": ("B2B Storefront Readiness Score", "Total Score", "Band", "Field Reference", "Dimension", "Earned", "Max", "Gap", "Priority Remediation"),
    "zh": ("外贸独立站买方回查评分", "综合总分", "评级区间", "实测参照", "评估维度", "得分", "满分", "扣分", "优先修复顺序"),
    "de": ("B2B-Website-Reifegradbewertung", "Gesamtpunktzahl", "Einstufung", "Feldvergleich", "Dimension", "Erreicht", "Max.", "Lücke", "Priorisierte Maßnahmen"),
    "es": ("Evaluación de Madurez Web B2B", "Puntuación Total", "Nivel", "Referencia", "Dimensión", "Obtenido", "Máx.", "Brecha", "Prioridad de Mejora"),
}


@dataclass(frozen=True)
class DimensionScore:
    key: str
    label: str
    earned: int
    max_points: int
    gap: int
    missing_checks: list[str]


@dataclass(frozen=True)
class StorefrontReport:
    site_label: str
    total_score: int
    max_score: int
    band: str
    buyer_reference_line: int
    factory_field_average: int
    dimensions: list[DimensionScore]
    priority_dimensions: list[str]


def _strict_bool(value: Any) -> bool:
    if isinstance(value, bool):
        return value
    if isinstance(value, (int, float)):
        return value == 1
    if isinstance(value, str):
        norm = value.strip().lower()
        if norm in {"true", "1", "yes", "y"}:
            return True
        if norm in {"false", "0", "no", "n", ""}:
            return False
    return False


def score_storefront(payload: dict[str, Any], lang: str = "en") -> StorefrontReport:
    checks = payload.get("checks", {})
    dimensions: list[DimensionScore] = []
    total = 0

    for dim_key, max_pts, check_keys, labels in RUBRIC:
        per_check = max_pts // len(check_keys)
        earned = 0
        missing: list[str] = []
        for ck in check_keys:
            if _strict_bool(checks.get(ck, False)):
                earned += per_check
            else:
                missing.append(ck)
        total += earned
        dimensions.append(
            DimensionScore(
                key=dim_key,
                label=labels[lang],
                earned=earned,
                max_points=max_pts,
                gap=max_pts - earned,
                missing_checks=missing,
            )
        )

    band_key = "strong" if total >= 75 else ("moderate" if total >= 56 else "critical")
    priorities = [d.label for d in sorted(dimensions, key=lambda x: (-x.gap, x.key)) if d.gap > 0][:3]

    return StorefrontReport(
        site_label=str(payload.get("site_label", "Sample Industrial Storefront")),
        total_score=total,
        max_score=100,
        band=BANDS[band_key][lang],
        buyer_reference_line=75,
        factory_field_average=56,
        dimensions=dimensions,
        priority_dimensions=priorities,
    )


def render_report(report: StorefrontReport, fmt: str = "markdown", lang: str = "en") -> str:
    if fmt == "json":
        return json.dumps(asdict(report), ensure_ascii=False, indent=2)

    u = UI[lang]
    lines = [
        f"# {u[0]} — {report.site_label}",
        "",
        f"- **{u[1]}**: **{report.total_score} / {report.max_score}**",
        f"- **{u[2]}**: {report.band}",
        f"- **{u[3]}**: {report.factory_field_average}/100 avg · {report.buyer_reference_line}/100 buyer threshold",
        "",
        f"| {u[4]} | {u[5]} | {u[6]} | {u[7]} |",
        "|---|---:|---:|---:|",
    ]
    for d in report.dimensions:
        lines.append(f"| {d.label} | {d.earned} | {d.max_points} | -{d.gap} |")

    if report.priority_dimensions:
        lines.extend(["", f"## {u[8]}"])
        for idx, name in enumerate(report.priority_dimensions, 1):
            lines.append(f"{idx}. {name}")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Score a 12-point B2B storefront audit offline.")
    parser.add_argument("--input", required=True, help="Path to storefront audit JSON.")
    parser.add_argument("--lang", default="en", choices=["en", "zh", "de", "es"])
    parser.add_argument("--format", default="markdown", choices=["markdown", "json"])
    args = parser.parse_args(argv)
    payload = json.loads(Path(args.input).read_text(encoding="utf-8"))
    report = score_storefront(payload, lang=args.lang)
    print(render_report(report, fmt=args.format, lang=args.lang))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
