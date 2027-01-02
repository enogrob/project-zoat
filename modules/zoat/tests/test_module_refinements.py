"""Check the declared boundaries of reviewed module refinements."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[3]


class ModuleRefinementTest(unittest.TestCase):
    def test_reviewed_workflows(self):
        cases = {
            "ebooks/calibre/calibre.zoat": ("request :book_selection", "inquire :selected_passages"),
            "philosophy/krishnamurti/krishnamurti.zoat": (
                "when: :private_access_authorized", "when: :public_sources_requested"),
            "videos/youtube/youtube.zoat": (
                "understand :video_metadata", "understand :transcript_findings"),
            "blogs/zoatworks/zoatworks.zoat": (
                "assess :draft, for: :publication_readiness", "before: :publish"),
            "skills/evaluation/evaluation.zoat": (
                "inspect :requested_skill", "prohibit :implicit_activation"),
        }
        for path, terms in cases.items():
            with self.subTest(path=path):
                source = (ROOT / "modules" / path).read_text()
                for term in terms:
                    self.assertIn(term, source)

    def test_review_record_is_linked(self):
        spec = (ROOT / "docs/zoat-language-specification.md").read_text()
        self.assertIn("zoat-module-refinement-review.md", spec)
        self.assertTrue((ROOT / "docs/zoat-module-refinement-review.md").is_file())


if __name__ == "__main__":
    unittest.main()
