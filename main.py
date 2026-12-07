"""Quantum One-Liner Sprint - entry writer (revision pass).

Writes the competition entry line to $MAKEFUN_OUTPUT_DIR/entry.txt.
Exactly one line, no trailing newline, at most 280 characters.
"""

from __future__ import annotations

import os
import sys

ENTRY_LINE = "I was a genius for 40 microseconds — then the fridge sneezed and I forgot everything."
MAX_ENTRY_CHARS = 280
OUTPUT_FILE_NAME = "entry.txt"


def entry_line() -> str:
    """Return the competition entry line, exactly as submitted."""
    return ENTRY_LINE


def check_line(line: str) -> None:
    """Reject anything that is not exactly one short line."""
    if not line:
        raise ValueError("entry line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if line.strip() != line:
        raise ValueError("entry line must not start or end with whitespace")
    if len(line) > MAX_ENTRY_CHARS:
        raise ValueError(
            f"entry line is {len(line)} chars, over the {MAX_ENTRY_CHARS} limit"
        )


def resolve_output_dir() -> str:
    """Resolve the output directory from the environment."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not directory:
        raise SystemExit("MAKEFUN_OUTPUT_DIR is not set")
    return directory


def main() -> int:
    line = entry_line()
    check_line(line)

    directory = resolve_output_dir()
    os.makedirs(directory, exist_ok=True)
    target = os.path.join(directory, OUTPUT_FILE_NAME)

    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)

    with open(target, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != line:
        raise SystemExit("round-trip check failed: entry.txt does not match")
    if os.path.getsize(target) != len(line.encode("utf-8")):
        raise SystemExit("size check failed: entry.txt byte count mismatch")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
