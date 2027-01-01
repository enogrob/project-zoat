"""Check declared acceptance boundaries; host behavior requires separate validation."""
import sys
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "catalogs/tests"))
from contract_support import declaration, contains, ordered


class ContractTest(unittest.TestCase):
    def test_resolution_does_not_execute(self):
        body = declaration(self, "catalogs/workflows/resolution.zoat", "workflow", "catalog_resolution")
        ordered(self, body, "match :requested_identifier", "resolve :catalog_path",
                "verify :kind, :identifier, :revision")
        contains(self, body, "prohibit :implicit_execution, :unverified_resolution")

    def test_discovery_waits_for_selection(self):
        body = declaration(self, "catalogs/workflows/discovery.zoat", "workflow", "catalog_discovery")
        contains(self, body, "wait_for :user_selection", "prohibit :implicit_activation, :unapproved_installation")

if __name__ == "__main__":
    unittest.main()
