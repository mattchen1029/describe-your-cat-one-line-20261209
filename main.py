#!/usr/bin/env python3
"""Describe Your Cat in One Line — make.fun entry.

Writes one line (at most 200 characters) describing the cat to
/output/entry.txt, the path the grader reads.
"""

import os

# The line: one cat, one exact detail each of looks, habit and crime.
# Revised after the first run: tighter parallel structure — "clocks in /
# clocks out" frames the 4 a.m. ritual as a work shift, and "marching"
# is a truer verb than "walking" for a cat crossing a sleeping face.
LINE = (
    "Miso, a one-eyed tabby the colour of burnt toast, clocks in at 4 a.m. "
    "by marching across my face, then clocks out by shoving the fern off "
    "the windowsill."
)


def main() -> None:
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    text = LINE.strip()
    if not 1 <= len(text) <= 200:
        raise SystemExit(f"entry is {len(text)} characters, must be 1-200")
    if "\n" in text:
        raise SystemExit("entry must be a single line")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to {output_path}")


if __name__ == "__main__":
    main()
