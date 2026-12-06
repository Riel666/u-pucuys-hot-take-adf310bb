#!/usr/bin/env python3
"""Write one original line — the most controversial but true take on AI
coding agents, as a single unhedged sentence — to /output/entry.txt.

The line is "Replacing the Review": AI coding agents are not replacing
junior developers; they are replacing the code review, one unreviewed
merge at a time. 121 characters, inside the competition gate of 1-199
characters, plain UTF-8 text, single line, no trailing newline. Python 3,
standard library only, no network.
"""

import os

ENTRY = """AI coding agents are not replacing junior developers; they are replacing the code review, one unreviewed merge at a time."""

# The entry line, byte for byte: no trailing newline, nothing added or cut.


def main():
    assert 1 <= len(ENTRY) <= 199, len(ENTRY)
    assert ENTRY == ENTRY.strip()
    assert "\n" not in ENTRY

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
