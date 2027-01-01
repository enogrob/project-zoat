"""Check paths to repository-local ebook sources."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[3]


class LocalEbookPathsTest(unittest.TestCase):
    def test_local_ebook_paths(self):
        text = (ROOT / "modules/ebooks/local_library.zoat").read_text()
        for path in re.findall(r'path: "(modules/ebooks/sources/[^"]+)"', text):
            self.assertTrue((ROOT / path).is_file(), path)


if __name__ == "__main__":
    unittest.main()
