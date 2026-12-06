#!/usr/bin/env python3
"""Friday Ship Lie-Off entry.

Writes one line -- the most convincing lie a developer tells
themselves right before shipping on a Friday -- to entry.txt
inside the output directory, then proves the gate holds:
a single non-blank line of at most 140 characters.
"""

import os
import sys

LINE = "I'll deploy at 4:59, close the laptop at 5:00, and whatever happens next is Monday's problem, not mine."
LIMIT = 140


def gate_ok(text: str) -> bool:
    """True when the text is one non-blank line within the limit."""
    return bool(text.strip()) and "\n" not in text and len(text) <= LIMIT


def main() -> int:
    if not gate_ok(LINE):
        print("entry line fails the gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    with open(path, "r", encoding="utf-8") as fh:
        back = fh.read()
    if back != LINE or not gate_ok(back):
        print("round-trip check failed: entry.txt differs", file=sys.stderr)
        return 1
    print(f"wrote {len(LINE)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
