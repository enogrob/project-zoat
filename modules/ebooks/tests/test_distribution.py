"""Check distribution boundaries. Rights decisions still require human review."""
from pathlib import Path
import re
import subprocess
import unittest

ROOT = Path(__file__).resolve().parents[3]
BOOK_EXTENSIONS = {".pdf", ".epub", ".mobi", ".azw", ".azw3", ".djvu"}


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True)


class EbookDistributionTest(unittest.TestCase):
    def test_no_tracked_ebook_binaries_in_private_or_module_locations(self):
        tracked = git("ls-files", "-z", "--", "src/ebooks", "modules/ebooks").split("\\0")
        books = [path for path in tracked if path and Path(path).suffix.lower() in BOOK_EXTENSIONS]
        self.assertEqual(books, [], "Keep authorized local copies outside the public repository")

    def test_private_locations_are_ignored(self):
        for name in ("ebook01.pdf", "ebook04.epub"):
            path = "src/ebooks/" + name
            self.assertEqual(git("check-ignore", "--no-index", path).strip(), path)

    def test_ebook_sources_separate_reference_and_local_paths(self):
        content = (ROOT / "modules/ebooks/local_library/local_library.zoat").read_text()
        blocks = re.findall(r'^source :(\w+),\n(.*?)(?=^source |^rag |\Z)', content, re.M | re.S)
        books = [(name, body) for name, body in blocks if "type: :ebook" in body]
        self.assertTrue(books)
        for name, body in books:
            with self.subTest(name=name):
                self.assertRegex(body, r'reference_uri: "https?://')
                if "provider: :local" in body:
                    self.assertIn("binding: :required", body)
                    self.assertRegex(body, r'path: "src/ebooks/[^"]+"')
                else:
                    self.assertRegex(body, r'fallback_path: "src/ebooks/[^"]+"')


if __name__ == "__main__":
    unittest.main()
