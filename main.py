#!/usr/bin/env python3
"""Write a one-line late excuse entry for make.fun program/v1."""

import os
from pathlib import Path

ENTRY = (
    "Sorry I'm late; I hid my keys from burglars last night, "
    "and apparently I hid them from myself even better."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, "entry must be 1-160 characters"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
