"""Resolve the repository's catalog declarations without executing ZOAT."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[3]
ENTRY = re.compile(
    r'^  (source|rag|agent|agent_group|workflow|session_template|session|skill) :(\w+),'
    r'\s*definition: "([^"]+)"([^\n]*(?:\n    [^\n]+)*)', re.M
)
KINDS = "source|rag|agent|agent_group|workflow|session_template|session|skill"


def skill_metadata(text):
    result = {}
    for name, body in re.findall(r'^skill :(\w+),\s*(.*?)(?=^skill |\Z)', text, re.M | re.S):
        aliases = re.search(r'aliases: \[([^\]]*)\]', body)
        path = re.search(r'path: "([^"]+)"', body)
        result[name] = (set(re.findall(r':(\w+)', aliases[1])) if aliases else set(),
                        path[1] if path else None)
    return result


def add_name(names, kind, name, target):
    key = kind, name
    if key in names:
        raise ValueError(f"Ambiguous {key}: {names[key]} and {target}")
    names[key] = target


class IdentifierResolutionTest(unittest.TestCase):
    def test_registered_entries_resolve_uniquely(self):
        index = (ROOT / "catalogs/index.zoat").read_text()
        catalogs = re.findall(r'catalog :(\w+), path: "([^"]+)"', index)
        names = {}
        for catalog, path in catalogs:
            if catalog == "modules":
                continue
            content = (ROOT / path).read_text()
            declarations = re.findall(rf'^  ({KINDS}) :(\w+),', content, re.M)
            entries = list(ENTRY.finditer(content))
            self.assertEqual(len(declarations), len(entries), path)
            self.assertTrue(entries, path)
            for entry in entries:
                kind, name, target, extra = entry.groups()
                target_path = (ROOT / target).resolve()
                self.assertTrue(target_path.is_relative_to(ROOT), target)
                self.assertTrue(target_path.is_file(), target)
                definition = target_path.read_text()
                self.assertRegex(definition, rf'(?m)^{kind} :{name}\b', target)
                add_name(names, kind, name, target)
                if kind == "skill":
                    aliases, skill_path = skill_metadata(definition)[name]
                    indexed = re.search(r'aliases: \[([^\]]*)\]', extra)
                    self.assertEqual(aliases, set(re.findall(r':(\w+)', indexed[1])) if indexed else set(), name)
                    self.assertIn(f'path: "{skill_path}"', extra, name)
                    self.assertTrue((ROOT / skill_path).is_file(), skill_path)
                    for alias in aliases:
                        add_name(names, kind, alias, target + "#" + name)
        self.assertTrue(names)

    def test_workflow_skill_and_session_references(self):
        indexed = {}
        for catalog in ("skills", "workflows", "sessions"):
            content = (ROOT / f"catalogs/{catalog}.zoat").read_text()
            indexed[catalog] = {(kind, name) for kind, name in
                                re.findall(rf'^  ({KINDS}) :(\w+),', content, re.M)}
        mapping = {"use_skill": ("skills", "skill"), "follow": ("workflows", "workflow"),
                   "use_session": ("sessions", "session"),
                   "use_template": ("sessions", "session_template")}
        for file in (ROOT / "modules").rglob("*.zoat"):
            for verb, name in re.findall(r'^\s*(use_skill|follow|use_session|use_template) :(\w+)',
                                         file.read_text(), re.M):
                catalog, kind = mapping[verb]
                self.assertIn((kind, name), indexed[catalog], f"{file}: {verb} :{name}")

    def test_duplicate_alias_is_rejected(self):
        names = {}
        add_name(names, "skill", "example", "first")
        with self.assertRaises(ValueError):
            add_name(names, "skill", "example", "second")
        add_name(names, "source", "example", "different namespace")

    def test_module_entry_domains_match_paths(self):
        text = (ROOT / "catalogs/modules.zoat").read_text()
        entries = re.findall(r'entry :(\w+),\s*kind: :module,\s*domain: :(\w+),\s*path: "([^"]+)"', text)
        self.assertTrue(entries)
        self.assertEqual(len(entries), len(re.findall(r'^  entry ', text, re.M)))
        self.assertEqual(len(entries), len({name for name, _, _ in entries}))
        for name, domain, path in entries:
            self.assertEqual(Path(path).parts[:2], ("modules", domain), name)
            self.assertTrue((ROOT / path).is_file(), path)


if __name__ == "__main__":
    unittest.main()
