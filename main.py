#!/usr/bin/env python3
"""Write this entry's one-liner joke to the output file.

The grader runs this program (Python 3.13, program/v1) and reads the
single line it writes to /output/entry.txt (or to argv[1] when given).
"""

import os
import sys

JOKE = "I told my houseplants I'd water them tomorrow for a month straight — turns out tomorrow isn't a watering schedule, it's a funeral plan."


def main() -> None:
    assert "\n" not in JOKE and "\r" not in JOKE, "joke must be one line"
    assert 1 <= len(JOKE) <= 200, "joke must be 1-200 characters"
    assert JOKE.strip() == JOKE and JOKE.strip(), "no padding or blanks"

    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
