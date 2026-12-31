#!/usr/bin/env python3
"""Build and validate the standalone Chrome extension ZIP."""
import json
from html.parser import HTMLParser
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "zoat-chatgpt-bridge"
version = json.loads((SOURCE / "manifest.json").read_text())["version"]
PACKAGE = f"{SOURCE.name}-v{version}"
OUTPUT = ROOT / f"{PACKAGE}.zip"


class LocalAssets(HTMLParser):
    def __init__(self):
        super().__init__()
        self.paths = set()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag in ("script", "img") and attrs.get("src"):
            src = attrs["src"]
            if not src.startswith(("https:", "http:", "data:")):
                self.paths.add(src)


manifest = json.loads((SOURCE / "manifest.json").read_text())
required = {"manifest.json", "options.html", "options.js", "blog.js",
            "github.js", "github.css", "background.js", "chatgpt.js"}
required.add(manifest["options_page"])
required.add(manifest["background"]["service_worker"])
required.update(manifest["icons"].values())
required.update(manifest.get("action", {}).get("default_icon", {}).values())
for script in manifest.get("content_scripts", []):
    required.update(script.get("js", []))
    required.update(script.get("css", []))
for html in list(required):
    if html.endswith(".html") and (SOURCE / html).is_file():
        assets = LocalAssets()
        assets.feed((SOURCE / html).read_text())
        required.update(assets.paths)
missing = sorted(name for name in required if not (SOURCE / name).is_file())
if missing:
    raise SystemExit("Missing extension files: " + ", ".join(missing))

files = sorted(path for path in SOURCE.rglob("*") if path.is_file()
               and not any(part.startswith(".") for part in path.relative_to(SOURCE).parts))
with ZipFile(OUTPUT, "w", compression=ZIP_DEFLATED) as archive:
    for path in files:
        name = f"{PACKAGE}/{path.relative_to(SOURCE).as_posix()}"
        entry = ZipInfo(name, date_time=(2026, 1, 1, 0, 0, 0))
        entry.compress_type = ZIP_DEFLATED
        entry.external_attr = 0o100644 << 16
        archive.writestr(entry, path.read_bytes())

with ZipFile(OUTPUT) as archive:
    if archive.testzip() is not None:
        raise SystemExit("ZIP integrity check failed")
    for path in files:
        name = f"{PACKAGE}/{path.relative_to(SOURCE).as_posix()}"
        if archive.read(name) != path.read_bytes():
            raise SystemExit("ZIP content mismatch: " + name)
print(OUTPUT)
