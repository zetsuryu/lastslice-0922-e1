#!/usr/bin/env python3
"""Last Slice, One Line — entry #1.

Writes one line in the voice of the last slice of pizza left in the box
that nobody took, to /output/entry.txt (1-140 chars, UTF-8, stdlib only).
"""

import os

LINE = "I'm not the last slice. I'm the slice that survived the negotiations, the diet talk, and Dave saying \"I'm full\" twice."


def main() -> None:
    # Gate guard: the sealed scorer only accepts 1-140 UTF-8 chars.
    if not 1 <= len(LINE) <= 140 or not LINE.strip():
        raise ValueError(f"entry line is {len(LINE)} chars, must be 1-140")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
