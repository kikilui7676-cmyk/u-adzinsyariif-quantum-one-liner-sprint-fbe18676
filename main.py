#!/usr/bin/env python3
"""Quantum One-Liner Sprint - entry v2 (decoherence complaint).

Writes exactly one line, at most 280 characters, to
$MAKEFUN_OUTPUT_DIR/entry.txt. The line is the quantum computer's own
complaint: it was briefly a genius, then the fridge sneezed.
"""

import os
from pathlib import Path

MAX_CHARS = 280

SEGMENTS = [
    "I was a genius for 40 microseconds",
    "then the fridge sneezed",
    "and I forgot everything.",
]


def build_line():
    first, rest = SEGMENTS[0], SEGMENTS[1:]
    line = first + " \u2014 " + " ".join(rest)
    if "\n" in line or "\r" in line:
        raise ValueError("line must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "line is %d chars, over the %d cap" % (len(line), MAX_CHARS)
        )
    return line


def main():
    line = build_line()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(line, encoding="utf-8", newline="")
    if target.read_text(encoding="utf-8") != line:
        raise ValueError("round-trip check failed: entry.txt mismatch")


if __name__ == "__main__":
    main()
