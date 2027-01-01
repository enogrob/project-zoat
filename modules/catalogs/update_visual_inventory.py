"""Refresh the catalog inventory in docs/zoat-catalog-visual-map.md."""
import argparse
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[2]
DOC = ROOT / "docs/zoat-catalog-visual-map.md"
KINDS = "source|agent|agent_group|rag|skill|session|session_template|workflow"
CATALOGS = ("sources", "agents", "agent_groups", "rags", "skills", "sessions", "workflows", "modules")
START = "## Inventory\n"
END = "<!-- end catalog inventory -->"


def field(body, name):
    match = re.search(rf'^  {name}(?: |: )(?::(\w+)|"([^"]*)")', body, re.M)
    if not match:
        return "—"
    return match[2] if match[2] is not None else f"`:{match[1]}`"


def declaration(path, kind, name):
    text = (ROOT / path).read_text()
    match = re.search(rf'^{kind} :{name}\b(.*?)(?=^\w+ :|\Z)', text, re.M | re.S)
    if not match:
        raise ValueError(f"Missing {kind} {name} in {path}")
    return match[1]


def inventory():
    rows = {}
    for catalog in CATALOGS:
        text = (ROOT / f"catalogs/{catalog}.zoat").read_text()
        entries = []
        if catalog == "modules":
            for name, domain, path in re.findall(
                r'^  entry :(\w+),\s*kind: :module,\s*domain: :(\w+),\s*path: "([^"]+)"', text, re.M
            ):
                entries.append((name, "module", path, f"`:{domain}`"))
        else:
            for kind, name, path in re.findall(
                rf'^  ({KINDS}) :(\w+),\s*definition: "([^"]+)"', text, re.M
            ):
                body = declaration(path, kind, name)
                if kind == "source":
                    detail = field(body, "type")
                    if "provider: :google_drive" in body:
                        detail += " / Google Drive binding"
                elif kind == "rag":
                    detail = field(body, "kind") + " / " + field(body, "profile")
                elif kind == "agent":
                    detail = field(body, "role")
                elif kind == "skill":
                    aliases = re.search(r'^  aliases: \[([^\]]*)\]', body, re.M)
                    detail = aliases[1] if aliases else "—"
                elif kind == "agent_group":
                    detail = ", ".join(f"`:{n}`" for n in re.findall(r'^  agent :(\w+)', body, re.M)) or "—"
                else:
                    detail = field(body, "intention")
                entries.append((name, kind, path, detail))
        if not entries:
            raise ValueError(f"Empty or unrecognized catalog: {catalog}")
        rows[catalog] = entries
    lines = [START.rstrip(), "", "Counts and definitions below are generated from the current catalog indexes.", "",
             "| Catalog | Entries |", "| --- | ---: |"]
    for catalog, entries in rows.items():
        lines.append(f"| [{catalog}](../catalogs/{catalog}.zoat) | {len(entries)} |")
    for catalog, entries in rows.items():
        lines.extend(["", f"## {catalog.replace('_', ' ').title()}", "",
                      "| Identifier | Kind | Definition | Details |", "| --- | --- | --- | --- |"])
        for name, kind, path, detail in entries:
            detail = detail.replace("|", "\\|")
            lines.append(f"| `:{name}` | `:{kind}` | [File](../{path}) | {detail} |")
    return "\n".join(lines) + "\n\n" + END


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    text = DOC.read_text()
    before, rest = text.split(START, 1)
    _, after = rest.split(END, 1)
    updated = before + inventory() + after
    if args.check:
        if updated != text:
            print("Catalog visual inventory is out of date", file=sys.stderr)
            return 1
    else:
        DOC.write_text(updated)
    return 0


if __name__ == "__main__":
    sys.exit(main())
