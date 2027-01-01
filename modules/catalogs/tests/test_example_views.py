"""Check that copyable example pages match their ZOAT inputs."""
# Crafted (c) 2027 by Zoatworks - Turning Complexity into Understanding

from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[3]


class ExampleViewsTest(unittest.TestCase):
    def test_example_views_are_current(self):
        subprocess.run(
            [sys.executable, "modules/catalogs/update_example_views.py", "--check"],
            cwd=ROOT,
            check=True,
        )


if __name__ == "__main__":
    unittest.main()
