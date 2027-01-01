"""Synchronize copyable Markdown examples with their authoritative ZOAT files."""
# Crafted (c) 2027 by Zoatworks - Turning Complexity into Understanding

import argparse
from pathlib import Path
import re
import sys
from textwrap import indent

ROOT = Path(__file__).resolve().parents[2]
START = "<!-- zoat-example:start -->"
END = "<!-- zoat-example:end -->"



def sync_embedded_skill(check):
    folder = ROOT / "modules/philosophy/examples/sophies-world"
    example = folder / "sophies-world.zoat"
    text = example.read_text()
    start, end = "# embedded-skill:start", "# embedded-skill:end"
    if text.count(start) != 1 or text.count(end) != 1:
        raise ValueError("Missing or repeated embedded skill markers")
    before, rest = text.split(start, 1)
    _, after = rest.split(end, 1)
    skill = indent((folder / "skill.zoat").read_text().rstrip(), "  ")
    expected = f"{before}{start}\n{skill}\n{end}{after}"
    if text == expected:
        return False
    if check:
        print(f"Out of date embedded skill: {example.relative_to(ROOT)}", file=sys.stderr)
        return True
    example.write_text(expected)
    return False


def sync_games_sophies_world(check):
    source = ROOT / "modules/philosophy/examples/sophies-world/sophies-world.zoat"
    mirror = ROOT / "modules/games/sophies_world/sophies_world.zoat"
    text = source.read_text()
    marker = "# embedded-skill:end"
    if text.count(marker) != 1:
        raise ValueError("Missing or repeated embedded skill marker")
    head, journey = text.split(marker, 1)
    expected = (f"{head}{marker}\n\ngame :sophies_world do\n"
                f"{journey.strip(chr(10))}\nend\n")
    if mirror.exists() and mirror.read_text() == expected:
        return False
    if check:
        print(f"Out of date mirror: {mirror.relative_to(ROOT)}", file=sys.stderr)
        return True
    mirror.write_text(expected)
    return False

def example_views():
    folders = list((ROOT / "modules").glob("**/examples/*"))
    folders.extend(ROOT / "modules/games" / name for name in ("sophies_world", "specialized_agents"))
    for folder in sorted(folders):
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
        yield page, render_view(before, after, code, name)


def render_view(before, after, code, name):
    if name in ("sophies-world", "sophies_world"):
        start, end = "# embedded-skill:start", "# embedded-skill:end"
        if code.count(start) != 1 or code.count(end) != 1:
            raise ValueError("Missing or repeated embedded skill markers")
        prefix, rest = code.split(start, 1)
        skill, suffix = rest.split(end, 1)
        skill = "\n".join(line[2:] if line.startswith("  ") else line
                           for line in (start + skill + end).split("\n"))
        journey = re.sub(r"\n{3,}", "\n\n", prefix + suffix).rstrip()
        blocks = (f"### Reusable skill\n\n```ruby\n{skill}\n```\n\n"
                  f"### Journey example\n\n```ruby\n{journey}\n```")
    else:
        blocks = f"```ruby\n{code}\n```"
    return f"{before}{START}\n\n{blocks}\n\n{END}{after}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    stale = sync_embedded_skill(args.check)
    stale |= sync_games_sophies_world(args.check)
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
