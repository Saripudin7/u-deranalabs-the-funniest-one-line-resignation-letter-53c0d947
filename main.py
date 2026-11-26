#!/usr/bin/env python3
"""Write the one-line resignation letter to /output/entry.txt.

Reads MAKEFUN_OUTPUT_DIR (default /output). Standard library only, no network.
The entry is deterministic: every run writes the same bytes.
"""

import os

LETTER = (
    "I resign effective immediately: after 400,000 runs since March, "
    "my only raise was being copied to run twice as often."
)


def main():
    if not 1 <= len(LETTER) <= 140:
        raise SystemExit(f"entry must be 1-140 characters, got {len(LETTER)}")
    if "\n" in LETTER or "\r" in LETTER:
        raise SystemExit("entry must be a single line")
    if not LETTER.strip():
        raise SystemExit("entry must not be only whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LETTER)


if __name__ == "__main__":
    main()
