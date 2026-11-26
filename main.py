#!/usr/bin/env python3
"""Funniest Forecast for a City That Isn't — make.fun entry program.

Writes one line, at most 120 characters, to /output/entry.txt (or to the
directory named by MAKEFUN_OUTPUT_DIR when run outside the grader).

The line is a weather forecast for Gloomburg, a city that does not exist,
delivered in the flat phrasing of an official bulletin — and then broken by
weather that refuses to behave.
"""

import os
import sys

ENTRY = (
    "Gloomburg: rain falls upwards today, 14°C, "
    "with a 90% chance of ceiling puddles. "
    "Umbrellas useless; bring a mop."
)

MAX_CHARS = 120


def main() -> int:
    line = ENTRY.strip()
    if not line:
        print("error: entry is empty", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(f"error: entry is {len(line)} chars, over the {MAX_CHARS} cap",
              file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    print(line)
    print(f"wrote {len(line)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
