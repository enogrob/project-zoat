"""Check private ebook bindings without requiring private files in Git."""
from pathlib import Path
import re
import subprocess
import unittest

ROOT = Path(__file__).resolve().parents[3]


class LocalEbookPathsTest(unittest.TestCase):
    def test_private_ebook_paths(self):
        text = (ROOT / "modules/ebooks/local_library/local_library.zoat").read_text()
        paths = re.findall(r'(?:path|fallback_path): "(src/ebooks/[^"]+)"', text)
        self.assertEqual(len(paths), 7)
        self.assertEqual(len(set(paths)), 7)
        for path in paths:
            self.assertNotIn("..", Path(path).parts)
            tracked = subprocess.check_output(["git", "ls-files", "--", path], cwd=ROOT)
            self.assertFalse(tracked, f"Private ebook is tracked: {path}")
            # Private files may be absent in a fresh clone.
            if (ROOT / path).exists():
                self.assertTrue((ROOT / path).is_file(), path)


if __name__ == "__main__":
    unittest.main()
