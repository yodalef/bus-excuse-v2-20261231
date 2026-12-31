#!/usr/bin/env python3
"""Write the bus's one-sentence excuse to OUTPUT_DIR/entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Oh, I saw you waving — I just haven't forgiven you for ringing my bell "
    "three times last Tuesday, then hopping off a stop early like my whole "
    "route was a suggestion, so tonight the suggestion is walking."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
