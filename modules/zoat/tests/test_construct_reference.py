"""Check construct reference structure and reviewer integration without a Ruby runtime."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[3]
CONTRACTS = ROOT / "modules/zoat/language/constructs.zoat"
REVIEWER = ROOT / "modules/zoat/core_iop/core_iop.zoat"
SPEC = ROOT / "docs/zoat-language-specification.md"


class ConstructReferenceTest(unittest.TestCase):
    def test_contract_records_have_required_fields(self):
        text = CONTRACTS.read_text()
        records = re.findall(r"^construct :(\w+) do\n(.*?)^end$", text, re.M | re.S)
        names = [name for name, _ in records]
        self.assertEqual(len(names), len(set(names)))
        self.assertTrue({"intention", "inquire", "understand", "assess", "explain",
                         "source", "invoke", "apply_skill", "rag", "evolve"} <= set(names))
        self.assertTrue({"require", "prohibit", "preserve", "report", "validate", "handoff",
                         "request", "select", "retrieve", "resolve", "strategy", "phase",
                         "use_skill", "deep_understand", "walk", "review", "evaluate",
                         "execute", "wait", "generate"} <= set(names))
        for name, body in records:
            for field in ("layer", "status", "example", "purpose", "scope",
                          "inputs", "options", "constraint", "on_ambiguity", "host_boundary"):
                with self.subTest(construct=name, field=field):
                    self.assertRegex(body, rf"(?m)^  {field} ")

    def test_reviewer_references_contracts_and_separates_checks(self):
        text = REVIEWER.read_text()
        match = re.search(r"^agent :zoat_reviewer do\n(.*?)^end$", text, re.M | re.S)
        self.assertIsNotNone(match)
        body = match.group(1)
        self.assertIn("modules/zoat/language/constructs.zoat", body)
        self.assertIn("docs/zoat-language-specification.md", body)
        self.assertIn("No Ruby interpreter or external tool is required", body)
        self.assertIn("check :ruby_syntax, :tree_sitter_structure, when: :available", body)
        self.assertIn("unverified", body)

    def test_reviewer_applies_language_design_principle(self):
        text = REVIEWER.read_text()
        match = re.search(r"^agent :zoat_reviewer do\n(.*?)^end$", text, re.M | re.S)
        self.assertIsNotNone(match)
        body = match.group(1)
        self.assertIn("prefer :explicit_semantic_constructs, when: :meaning_preserved", body)
        self.assertIn("retain :guidance, when: :existing_constructs_insufficient", body)
        self.assertIn("Prefer explicit semantic constructs wherever possible", SPEC.read_text())

    def test_spec_links_reference(self):
        self.assertIn("../modules/zoat/language/constructs.zoat", SPEC.read_text())


if __name__ == "__main__":
    unittest.main()
