"""Check declared acceptance boundaries; host behavior requires separate validation."""
import sys
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "catalogs/tests"))
from contract_support import declaration, contains, ordered


class ContractTest(unittest.TestCase):
    def test_metadata_and_full_text_are_distinct(self):
        body = declaration(self, "research/papers/papers.zoat", "rag", "reference_metadata")
        contains(self, body, ":retrieve_metadata", ":doi", "Crossref is not a full-text library")
        body = declaration(self, "research/papers/papers.zoat", "rag", "research_papers")
        contains(self, body, ":version", "distinguish preprints from peer-reviewed publications")

if __name__ == "__main__":
    unittest.main()
