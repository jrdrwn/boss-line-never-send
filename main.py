#!/usr/bin/env python3
"""Write one line to your boss you'd never send, to /output/entry.txt.

The whole entry is a single fixed line: the "we're a family here" speech,
answered like family. Deterministic by design — same bytes every run.
"""

import os
import sys

LINE = (
    "You keep saying we're a family here, so, Dad — the 2am 'quick "
    "question', my raise going to your nephew, my leave denied: "
    "I'm telling Mom."
)


def verify() -> int:
    """Print the line and its length, asserting the gate's shape rules."""
    print(LINE)
    print(f"characters: {len(LINE)}")
    assert 1 <= len(LINE) <= 200, "line must be 1-200 characters"
    assert "\n" not in LINE and "\r" not in LINE, "line must be one line"
    assert LINE.strip(), "line must not be only white space"
    print("verify: ok (1-200 chars, single line, not blank)")
    return 0


def main() -> int:
    if len(sys.argv) > 1 and sys.argv[1] == "--verify":
        return verify()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
