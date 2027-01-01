"""Check declared acceptance boundaries; host behavior requires separate validation."""
import sys
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "catalogs/tests"))
from contract_support import declaration, contains, ordered


class ContractTest(unittest.TestCase):
    def test_evolution_requires_approval_and_validation(self):
        body = declaration(self, "zoat/evolving_loop/evolving_loop.zoat", "workflow", "evolving_loop")
        ordered(self, body, "phase :proposal", "request :author_approval", "phase :implementation",
                "require :author_approval, :host_authorization", "phase :validation",
                "validate :tests", "phase :recording")
        contains(self, body, "before: :write", "before: :publish", "prohibit :unapproved_changes")

    def test_study_waits_for_learner(self):
        body = declaration(self, "zoat/learning/learning.zoat", "session", "study")
        contains(self, body, "use_skill :zoat_study", "wait for actual learner input")

if __name__ == "__main__":
    unittest.main()
