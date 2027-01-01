"""Check the illustrated example's files and declared teaching boundaries."""
# Crafted (c) 2027 by Zoatworks - Turning Complexity into Understanding

from pathlib import Path
import unittest
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[3]
EXAMPLE = ROOT / "modules/rails/examples/visual-learning-authorization"


class VisualLearningTest(unittest.TestCase):
    def test_example_requests_interactive_visual_learning(self):
        source = (EXAMPLE / "visual-learning-authorization.zoat").read_text()
        self.assertIn("walk :holoflux", source)
        self.assertIn("mode: :interactive", source)
        self.assertIn("approach: :visual_learning", source)
        self.assertNotIn("as: :mermaid", source)

    def test_figure_has_accessible_description(self):
        svg = ET.parse(EXAMPLE / "ownership.svg").getroot()
        ns = {"svg": "http://www.w3.org/2000/svg"}
        self.assertTrue(svg.attrib.get("viewBox"))
        for tag in ("title", "desc"):
            self.assertTrue(svg.findtext(f"svg:{tag}", namespaces=ns))

    def test_guidance_preserves_learner_boundary(self):
        for path in (".skills/zoat-holoflux/holoflux.zoat",
                     ".skills/zoat-holoflux/holoflux-assistance.zoat"):
            guidance = (ROOT / path).read_text()
            self.assertIn("visual_learning_guidance", guidance)
            self.assertIn("wait_for :learner_response", guidance)
            self.assertIn(":drawing_unavailable", guidance)


if __name__ == "__main__":
    unittest.main()
