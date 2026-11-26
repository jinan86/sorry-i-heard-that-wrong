#!/usr/bin/env python3
"""Sorry, I Heard That Wrong — make.fun entry.

Writes the chosen one-line smart-speaker apology to /output/entry.txt.
The line is a fixed string: the program takes no input and performs no
network or file reads, so every run produces byte-identical output.
"""

import os
from pathlib import Path

ENTRY = "I misheard 'set a reminder' as 'set a raccoon free.' I apologize; the raccoon is now your problem."


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
