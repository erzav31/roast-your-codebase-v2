#!/usr/bin/env python3
"""Roast Your Codebase — one-line roast entry (program/v1).

Writes a single 102-character roast of my own codebase to /output/entry.txt.
No network, no secrets, no input files: the line is a fixed constant so both
grader runs produce byte-identical output.
"""

import os

ENTRY = "I roasted my own codebase: 214 files, 0 tests, and a README promising features the code has never met."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, f"entry length {len(ENTRY)} out of gate range"
    assert ENTRY.strip() == ENTRY, "entry must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
