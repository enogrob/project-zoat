"""Check declared acceptance boundaries; host behavior requires separate validation."""
import sys
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "catalogs/tests"))
from contract_support import declaration, contains, ordered


class ContractTest(unittest.TestCase):
    def test_discovery_and_evaluation_do_not_activate(self):
        for name, file in [("skills_discovery", "skills/discovery/discovery.zoat"),
                           ("skills_evaluation", "skills/evaluation/evaluation.zoat")]:
            with self.subTest(name=name):
                body = declaration(self, file, "workflow", name)
                contains(self, body, "prohibit :implicit_activation")

if __name__ == "__main__":
    unittest.main()
