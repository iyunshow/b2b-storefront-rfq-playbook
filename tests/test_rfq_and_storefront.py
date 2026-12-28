import json
import unittest
from pathlib import Path

from tools.rfq_checker import evaluate_rfq, render_assessment
from tools.storefront_scorer import RUBRIC, render_report, score_storefront

ROOT = Path(__file__).resolve().parent.parent


class TestRfqAndStorefront(unittest.TestCase):
    def test_rubric_totals_100_points(self) -> None:
        self.assertEqual(sum(item[1] for item in RUBRIC), 100)

    def test_storefront_scorer_all_languages(self) -> None:
        payload = json.loads((ROOT / "examples" / "sample_storefront_audit.json").read_text(encoding="utf-8"))
        for lang in ("en", "zh", "de", "es"):
            report = score_storefront(payload, lang=lang)
            self.assertEqual(report.total_score, 57)
            self.assertEqual(len(report.priority_dimensions), 3)
            md = render_report(report, fmt="markdown", lang=lang)
            js = json.loads(render_report(report, fmt="json", lang=lang))
            self.assertIn("57 / 100", md)
            self.assertEqual(js["total_score"], 57)

    def test_rfq_checker_detects_missing_drawing_and_warnings(self) -> None:
        payload = json.loads((ROOT / "examples" / "sample_rfq.json").read_text(encoding="utf-8"))
        for lang in ("en", "zh", "de", "es"):
            result = evaluate_rfq(payload, lang=lang)
            self.assertFalse(result.quoting_ready)
            self.assertEqual(result.critical_missing_count, 1)
            self.assertEqual(len(result.warnings), 2)
            md = render_assessment(result, fmt="markdown", lang=lang)
            js = json.loads(render_assessment(result, fmt="json", lang=lang))
            self.assertEqual(js["confirmed_count"], 13)
            self.assertTrue(len(md) > 100)

    def test_string_false_and_extended_vague_patterns(self) -> None:
        sf = score_storefront({"site_label": "Edge", "checks": {"legal_entity_domain_email": "false", "exact_grades_tolerances": True}}, lang="en")
        self.assertEqual(sf.total_score, 10)
        rfq = evaluate_rfq({
            "target_delivery_window": "ASAP please",
            "incoterms_destination": "FOB China",
            "order_annual_volume": 0,
        }, lang="en")
        self.assertEqual(len(rfq.warnings), 2)
        self.assertIn("Pilot & Annual Volume", rfq.confirmed)
        rfq_zh = evaluate_rfq({"target_delivery_window": "尽快发货", "incoterms_destination": "CIF (TBD)"}, lang="zh")
        self.assertEqual(len(rfq_zh.warnings), 2)

    def test_four_language_guides_and_workbooks_exist(self) -> None:
        required = [
            "README.md", "README.zh-CN.md", "README.de.md", "README.es.md",
            "LICENSE", "CITATION.cff", "CHANGELOG.md", "llms.txt",
            "templates/b2b-rfq-handover-workbook-en.xlsx",
            "templates/b2b-rfq-handover-workbook-zh-CN.xlsx",
            "templates/b2b-rfq-handover-workbook-de.xlsx",
            "templates/b2b-rfq-handover-workbook-es.xlsx",
        ]
        for folder in (
            "01-storefront-12-point-audit-rubric",
            "02-rfq-handover-standard",
            "03-vertical-qualification-questions",
        ):
            for suffix in ("README.md", "README.zh-CN.md", "README.de.md", "README.es.md"):
                required.append(f"guides/{folder}/{suffix}")
        for rel in required:
            self.assertTrue((ROOT / rel).is_file(), f"Missing required file: {rel}")


if __name__ == "__main__":
    unittest.main()
