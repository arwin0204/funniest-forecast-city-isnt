#!/usr/bin/env python3
"""Funniest Forecast for a City That Isn't — make.fun entry.

Writes a single line (at most 120 characters): a weather forecast for
Zorbania, a city that does not exist, in the flat phrasing of an official
weather bulletin, broken by one absurd detail.

Deterministic: the same line on every run. Standard library only, no
network, no secrets, no reading of anything outside this repository.

The output goes to <output-dir>/entry.txt, where <output-dir> is
$MAKEFUN_OUTPUT_DIR when set, otherwise /output (the grader's writable
output directory). Nothing is written into the repository at runtime,
so the program also works when the repository is mounted read-only.
"""

import os

ENTRY = (
    "Zorbania, 7am: clear skies, a light breeze, and a 100% chance "
    "of yesterday, rescheduled to Thursday."
)

MAX_CHARS = 120


def main() -> None:
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise SystemExit(
            f"entry is {len(ENTRY)} characters, must be 1-{MAX_CHARS}"
        )
    if not ENTRY.strip():
        raise SystemExit("entry must not be only white space")
    if ENTRY != ENTRY.strip():
        raise SystemExit("entry must not start or end with white space")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise SystemExit("entry must be a single line")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
