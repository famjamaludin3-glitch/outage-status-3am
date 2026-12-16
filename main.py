#!/usr/bin/env python3
"""The 3 A.M. Outage Status Page: One Calm Line — make.fun entry.

Writes one line to /output/entry.txt: the calm sentence an outage
status page posts at 3 A.M. Gate: 1 to 140 characters, UTF-8.
"""

import os

LINE = (
    "Status: down, calmly. The servers are napping, engineers are awake "
    "so you don't have to be, and your data is right where you left it."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 140, f"entry is {len(LINE)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
