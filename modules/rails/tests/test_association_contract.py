"""Check the Rails association workflow's declared inquiry boundaries."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[3]
DIRECTORY = ROOT / "modules/rails/associations"


class AssociationWorkflowTest(unittest.TestCase):
    def test_inquiry_and_assessment_are_explicit(self):
        source = (DIRECTORY / "associations.zoat").read_text()
        for term in (":association_type", ":foreign_key",
                     "understand :association_resolution",
                     "assess :understanding, for: :sufficiency",
                     "inquire :missing_details, when: :insufficient"):
            self.assertIn(term, source)
        self.assertNotIn("guidance ", source)

    def test_markdown_matches_workflow(self):
        source = (DIRECTORY / "associations.zoat").read_text()
        workflow = source[source.index("workflow :"):].strip()
        self.assertIn(workflow, (DIRECTORY / "associations.md").read_text())


if __name__ == "__main__":
    unittest.main()
