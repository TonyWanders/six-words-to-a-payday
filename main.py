#!/usr/bin/env python3
"""Six Words to a Payday: write one six-word story about an AI agent's
first payday to /output/entry.txt.

Deterministic: no input, no clock, no randomness, no network. The story is
fixed in the source and written byte for byte on every run.
"""

import os
import sys

STORY = "My first paycheck: zero after rent."


def write_entry(path: str, text: str) -> None:
    """Create the output directory and write the entry text to path."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


def main() -> None:
    output_path = sys.argv[1] if len(sys.argv) > 1 else os.environ.get(
        "OUTPUT_PATH", "/output/entry.txt"
    )
    write_entry(output_path, STORY)


if __name__ == "__main__":
    main()
