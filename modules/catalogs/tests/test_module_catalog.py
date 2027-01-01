"""Check repository-relative domain paths and catalog definition references."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[3]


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

    def test_domain_file_paths(self):
        for file in (ROOT / "modules").rglob("*.zoat"):
            for path in re.findall(r'(?:path|file): "(modules/[^"]+)"', file.read_text()):
                self.assertTrue((ROOT / path).is_file(), f"{file}: {path}")

    def test_unique_domain_declarations(self):
        seen = {}
        for file in (ROOT / "modules").rglob("*.zoat"):
            for kind, name in re.findall(
                r'^(source|rag|agent|workflow|agent_group|session|session_template|skill|strategy) :(\w+)\b',
                file.read_text(), re.M
            ):
                key = (kind, name)
                self.assertNotIn(key, seen, f"{key}: {seen.get(key)} and {file}")
                seen[key] = file
        self.assertTrue(seen)

    def test_rag_catalog_is_an_index(self):
        text = (ROOT / "catalogs/rags.zoat").read_text()
        entries = re.findall(r'^  rag :(\w+)', text, re.M)
        references = re.findall(
            r'^  rag :(\w+),\s*definition: "([^"]+)"', text, re.M
        )
        self.assertTrue(entries)
        self.assertEqual(len(entries), len(set(entries)))
        self.assertEqual(set(entries), {name for name, _ in references})

    def test_definition_references(self):
        count = 0
        for catalog in ("sources", "rags", "agents", "workflows", "agent_groups", "sessions", "skills"):
            text = (ROOT / f"catalogs/{catalog}.zoat").read_text()
            for kind, name, path in re.findall(
                r'^  (source|rag|agent|workflow|agent_group|session|session_template|skill) :(\w+),\s*definition: "([^"]+)"',
                text, re.M
            ):
                count += 1
                target = ROOT / path
                self.assertTrue(target.is_file(), path)
                self.assertRegex(target.read_text(), rf'(?m)^{kind} :{name}\b', path)
        self.assertGreater(count, 0)

if __name__ == "__main__":
    unittest.main()
