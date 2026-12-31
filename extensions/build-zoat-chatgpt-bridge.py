#!/usr/bin/env python3
"""Build the standalone Chrome extension ZIP from its source folder."""
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "zoat-chatgpt-bridge"
OUTPUT = ROOT / "zoat-chatgpt-bridge.zip"

with ZipFile(OUTPUT, "w", compression=ZIP_DEFLATED) as archive:
    for path in sorted(SOURCE.rglob("*")):
        if not path.is_file() or any(part.startswith(".") for part in path.relative_to(SOURCE).parts):
            continue
        name = f"{SOURCE.name}/{path.relative_to(SOURCE).as_posix()}"
        entry = ZipInfo(name, date_time=(2026, 1, 1, 0, 0, 0))
        entry.compress_type = ZIP_DEFLATED
        entry.external_attr = 0o100644 << 16
        archive.writestr(entry, path.read_bytes())
print(OUTPUT)
