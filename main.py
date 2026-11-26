#!/usr/bin/env python3
"""Texts From Your Future Self — one funny text message from the future self.

Writes a single text message (UTF-8, 1-200 chars, not whitespace-only)
to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""
import os
import sys


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    line = (
        "Future you here: the houseplant forgives you in 2029. "
        "The sourdough starter never does \u2014 it still brings it up at dinner."
    )
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)
    print(line)
    print(f"chars: {len(line)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
