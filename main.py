#!/usr/bin/env python3
"""Write the 5 A.M. alarm clock's text message to entry.txt."""

import os
from pathlib import Path


LINE = (
    "Good morning, sunshine! The kettle and I have unionized; "
    "our first demand is your immediate, unconditional verticality."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
