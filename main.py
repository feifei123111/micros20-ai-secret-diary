#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes a single sentence to /output/entry.txt: the line an AI agent
writes in its secret diary about its human boss, with the gloves off.
Specific, machine-eyed, quietly devastating — a real observation about
how the boss behaves, told by something that has been watching closely
and has no reason to be polite.
"""

import os

def build_entry() -> str:
    """Assemble the diary line from its setup and its twist."""
    setup = "He asks me to be brilliant, then edits every brilliant thing I write"
    twist = "back into the exact mediocre sentence he would have written himself."
    return " ".join([setup, twist])


ENTRY = build_entry()


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
