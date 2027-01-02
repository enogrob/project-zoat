"""Check shared philosophy profiles and catalog references."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[3]
MODULE = "modules/philosophy/philosophy.zoat"


class PhilosophyProfilesTest(unittest.TestCase):
    def test_profiles_reference_registered_sources(self):
        text = (ROOT / MODULE).read_text()
        agents = (ROOT / "catalogs/agents.zoat").read_text()
        sources = (ROOT / "catalogs/sources.zoat").read_text()
        for name, source in (("socrates", "plato_apology"), ("plato", "plato_republic"),
                             ("aristotle", "aristotle_metaphysics")):
            with self.subTest(profile=name):
                body = text.split(f"agent :{name} do", 1)[1].split("\nend", 1)[0]
                self.assertIn(f"source :{source}", body)
                self.assertIn(":invented_quotations", body)
                self.assertIn(f'agent :{name},\n    definition: "{MODULE}"', agents)
                self.assertIn(f'source :{source},\n    definition: "{MODULE}"', sources)
                self.assertIn(f"source :{source},", text)


if __name__ == "__main__":
    unittest.main()
