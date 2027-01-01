"""Helpers for declaration-level acceptance checks. No host execution."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[3]


def declaration(test, file, kind, name):
    text = (ROOT / "modules" / file).read_text()
    match = re.search(rf'^{kind} :{name} do\n(.*?)^end\s*$', text, re.M | re.S)
    test.assertIsNotNone(match, f"Missing {kind} {name} in {file}")
    return match[1]


def contains(test, body, *requirements):
    for requirement in requirements:
        test.assertIn(requirement, body)


def ordered(test, body, *requirements):
    position = 0
    for requirement in requirements:
        index = body.find(requirement, position)
        test.assertGreaterEqual(index, 0, f"Missing or out of order: {requirement}")
        position = index + len(requirement)
