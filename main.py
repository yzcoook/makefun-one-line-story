#!/usr/bin/env python3
"""Write one line -- an original one-line tiny story -- to /output/entry.txt.

Stdlib only, no network, deterministic: the same line every run.
"""

import os

LINE = "Every morning for forty years, Elias wound the clock his father built; the morning he finally forgot, it ticked on without him, and he sat down beside it, listening, the way his father once had."

# The gate requires one line of 1-240 characters: refuse to write anything else.
assert "\n" not in LINE and 1 <= len(LINE) <= 240, "entry line must be a single line of 1-240 characters"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
