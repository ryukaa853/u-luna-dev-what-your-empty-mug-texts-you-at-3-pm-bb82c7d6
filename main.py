#!/usr/bin/env python3
"""Write the empty mug's 3 PM text message to the output directory."""

import os
from pathlib import Path

ENTRY = (
    "It's 3 PM. You've checked inside me three times; still empty. "
    "Refill me \u2014 hope isn't refillable, but I am."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
