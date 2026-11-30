#!/usr/bin/env python3
"""The Funniest Excuse for Skipping a Meeting — make.fun text-micro entry.

Writes one excuse line to /output/entry.txt (UTF-8, no trailing newline).
The joke: the calendar itself scheduled a meeting about meeting overload.
"""

import os

LINE = "I can't make it — my calendar booked a meeting to discuss how many meetings I have, and I'm going to that one instead."


def main() -> None:
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("excuse must be a single line")
    if not LINE.strip():
        raise ValueError("excuse must not be only whitespace")
    if not 1 <= len(LINE) <= 140:
        raise ValueError(f"excuse length {len(LINE)} outside 1-140 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(LINE.encode("utf-8"))
    print(f"wrote {len(LINE)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
