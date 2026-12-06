#!/usr/bin/env python3
"""Vibe Check entry: one funny, specific line naming the vibe my codebase gives off.

Writes the line to /output/entry.txt (UTF-8, 1-199 characters, not only whitespace).
Standard library only.
"""

import os

ENTRY = (
    "My codebase is an escape room designed by my past self: "
    "every door needs a key hidden in another room, "
    "the clues are in a comment from 2021, and I'm still inside."
)


def main() -> None:
    text = ENTRY.strip()
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if not (1 <= len(text) <= 199):
        raise SystemExit(f"entry is {len(text)} chars, must be 1-199")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
