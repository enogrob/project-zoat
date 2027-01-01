"""Check declared acceptance boundaries; host behavior requires separate validation."""
import sys
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "catalogs/tests"))
from contract_support import declaration, contains, ordered


class ContractTest(unittest.TestCase):
    def test_private_and_public_sources_are_separate(self):
        body = declaration(self, "philosophy/krishnamurti/krishnamurti.zoat", "workflow", "philosophy_krishnamurti")
        contains(self, body, "rag: :krishnamurti", "rag: :krishnamurti_public",
                 "when: :public_sources_requested", "preserve :source_uri, :title, :page_reference, :section")
        body = declaration(self, "philosophy/krishnamurti/krishnamurti.zoat", "rag", "krishnamurti")
        contains(self, body, "source :krishnamurti_collection", "require :source_binding, :authorized_access")

    def test_bohm_needs_supplied_sources(self):
        body = declaration(self, "philosophy/david_bohm/david_bohm.zoat", "workflow", "philosophy_david_bohm")
        ordered(self, body, "request :authorized_bohm_sources", "require :authorized_bohm_sources",
                "understand :ideas", "assess :understanding")

if __name__ == "__main__":
    unittest.main()
