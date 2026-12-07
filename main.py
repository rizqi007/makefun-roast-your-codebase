#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase — make.fun entry.

Writes one line of no more than 180 characters that roasts a codebase
with real wit: it names a specific flaw and lands as a joke on first read.
The line is a single sentence, plain UTF-8 text, no trailing newline.
Standard library only: no network, no model, no randomness.
"""

import os

ENTRY = "This codebase has a function called doStuff() that is 400 lines long, takes 11 arguments, and returns a boolean that is wrong in exactly the way nobody has time to check."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
