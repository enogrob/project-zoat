"""Check repository-relative domain paths and catalog definition references."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


class ModuleCatalogTest(unittest.TestCase):
    def test_registry_paths(self):
        text = (ROOT / "catalogs/index.zoat").read_text()
        entries = re.findall(r'catalog :(\w+), path: "([^"]+)"', text)
        self.assertTrue(entries)
        self.assertEqual(len(entries), len({name for name, _ in entries}))
        for name, path in entries:
            self.assertTrue((ROOT / path).is_file(), f"{name}: {path}")

    def test_module_paths(self):
        catalog = (ROOT / "catalogs/modules.zoat").read_text()
        paths = re.findall(r'path: "(modules/[^"]+\.zoat)"', catalog)
        self.assertTrue(paths)
        self.assertEqual(len(paths), len(set(paths)))
        for path in paths:
            self.assertTrue((ROOT / path).is_file(), path)

    def test_definition_references(self):
        count = 0
        for catalog in ("sources", "rags", "agents", "workflows", "agent_groups", "sessions"):
            text = (ROOT / f"catalogs/{catalog}.zoat").read_text()
            for kind, name, path in re.findall(
                r'^  (source|rag|agent|workflow|agent_group|session) :(\w+),\s*definition: "([^"]+)"',
                text, re.M
            ):
                count += 1
                target = ROOT / path
                self.assertTrue(target.is_file(), path)
                self.assertRegex(target.read_text(), rf'(?m)^{kind} :{name}\b', path)
        self.assertGreater(count, 0)

    def test_local_ebook_paths(self):
        text = (ROOT / "modules/ebooks/local_library.zoat").read_text()
        for path in re.findall(r'path: "(modules/ebooks/sources/[^"]+)"', text):
            self.assertTrue((ROOT / path).is_file(), path)


if __name__ == "__main__":
    unittest.main()
