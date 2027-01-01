"""Check documentation conventions that can be verified mechanically."""
import json
from pathlib import Path
import re
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[3]


class DocumentationVisualTest(unittest.TestCase):
    def test_mermaid_blocks_request_13px(self):
        for file in (ROOT / "docs").rglob("*.md"):
            text = file.read_text()
            for block in re.findall(r'```mermaid\s*\n(.*?)\n```', text, re.S):
                init = re.match(r'%%\{init:\s*(.*?)\}%%', block)
                self.assertIsNotNone(init, str(file))
                settings = json.loads(init[1])
                self.assertEqual(settings.get("themeVariables", {}).get("fontSize"), "13px", str(file))

    def test_documentation_rule_records_visual_defaults(self):
        rule = (ROOT / "docs/AGENTS.md").read_text()
        for setting in ("English", ":zoat_visual_mermaid", "visual_profile: :conversational",
                        "with: :emoticons", "font_size: 13", ":zoat_visual_text", ":zoat_visual_rich"):
            self.assertIn(setting, rule)

    def test_catalog_visual_inventory_is_current(self):
        result = subprocess.run([sys.executable, "modules/catalogs/update_visual_inventory.py", "--check"],
                                cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)


if __name__ == "__main__":
    unittest.main()
