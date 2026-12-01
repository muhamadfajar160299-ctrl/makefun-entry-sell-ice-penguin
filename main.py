#!/usr/bin/env python3
"""Drop the bundled one-line pitch into the grader's output folder."""

import os
import shutil
from pathlib import Path

ENTRY = "entry.txt"


def _check_entry(path):
    payload = path.read_bytes()
    if not payload or b"\x00" in payload:
        raise ValueError("entry payload is empty or contains NUL bytes")


def main():
    here = Path(__file__).resolve().parent
    _check_entry(here / ENTRY)
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(here / ENTRY, target_dir / ENTRY)
    os.chmod(target_dir / ENTRY, 0o644)


if __name__ == "__main__":
    main()
