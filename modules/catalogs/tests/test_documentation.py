"""Check local Markdown targets and the placement of domain examples."""
from pathlib import Path
import re
import unittest
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[3]


class DocumentationTest(unittest.TestCase):
    def test_local_markdown_links(self):
        files = [ROOT / "README.md", ROOT / "src/README.md"]
        for directory in ("modules", "catalogs", "docs", ".skills"):
            files.extend((ROOT / directory).rglob("*.md"))
        for file in files:
            for link in re.findall(r'!?\[[^\]\n]+\]\(([^\s)]+)\)', file.read_text()):
                target = urlsplit(link)
                if target.scheme or target.netloc or not target.path:
                    continue
                self.assertTrue((file.parent / unquote(target.path)).exists(),
                                f"{file.relative_to(ROOT)}: {link}")

    def test_examples_live_in_domain_directories(self):
        examples = list((ROOT / "modules").glob("*/examples"))
        self.assertTrue(examples)
        for directory in examples:
            self.assertTrue(any(directory.iterdir()), str(directory))
        self.assertFalse((ROOT / "examples").exists(), "Place examples with their domain")


if __name__ == "__main__":
    unittest.main()
