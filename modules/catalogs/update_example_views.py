"""Synchronize copyable Markdown examples with their authoritative ZOAT files."""
# Crafted (c) 2027 by Zoatworks - Turning Complexity into Understanding

import argparse
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
START = "<!-- zoat-example:start -->"
END = "<!-- zoat-example:end -->"


def example_views():
    for folder in sorted((ROOT / "modules").glob("*/examples/*")):
        if not folder.is_dir():
            continue
        name = folder.name
        script = folder / f"{name}.zoat"
        page = folder / f"{name}.md"
        if not script.is_file() or not page.is_file():
            raise ValueError(f"Missing example pair in {folder.relative_to(ROOT)}")
        text = page.read_text()
        if text.count(START) != 1 or text.count(END) != 1:
            raise ValueError(f"Missing or repeated view markers: {page}")
        before, rest = text.split(START, 1)
        _, after = rest.split(END, 1)
        code = script.read_text().rstrip()
        yield page, f"{before}{START}\n\n```ruby\n{code}\n```\n\n{END}{after}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    stale = False
    for page, expected in example_views():
        if page.read_text() != expected:
            if args.check:
                print(f"Out of date: {page.relative_to(ROOT)}", file=sys.stderr)
                stale = True
            else:
                page.write_text(expected)
    return int(stale)


if __name__ == "__main__":
    sys.exit(main())
