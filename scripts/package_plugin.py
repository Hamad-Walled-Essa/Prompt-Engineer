#!/usr/bin/env python3
"""Validate and create a portable plugin ZIP with plugin.json at archive root."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile


ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    manifest = json.loads((ROOT / "plugin.json").read_text(encoding="utf-8"))
    version = manifest["version"]
    default_output = ROOT.parent / f"{ROOT.name}-{version}.zip"
    output = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else default_output.resolve()

    subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "validate_package.py")],
        cwd=ROOT,
        check=True,
    )

    excluded_parts = {".git", "__pycache__", ".venv", "venv"}
    files = [
        path
        for path in ROOT.rglob("*")
        if path.is_file()
        and not excluded_parts.intersection(path.relative_to(ROOT).parts)
        and path.resolve() != output
    ]
    output.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(output, "w", compression=ZIP_DEFLATED, compresslevel=9) as archive:
        for path in sorted(files):
            archive.write(path, path.relative_to(ROOT).as_posix())

    print(f"Created {output}")
    print(f"Included {len(files)} files. plugin.json is at the ZIP root.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
