#!/usr/bin/env python3
"""The Friday Ship Lie-Off entry.

Writes the most convincing lie a developer tells themselves right
before shipping on a Friday to /output/entry.txt.
"""

import os

# The lie itself: Friday-me is already out the door, so Monday-me
# inherits whatever this merge does over the weekend. The punch is
# the hand-off: the person who ships it is never the person who
# has to live with it on Monday.
ENTRY = (
    "The tests are green, it's 4:59 on a Friday — ship it. "
    "If it breaks over the weekend, Monday me can blame Friday me. "
    "He's already gone."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
