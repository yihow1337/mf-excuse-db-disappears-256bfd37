#!/usr/bin/env python3
"""Write the competition artifact: the excuse, one line, to entry.txt.

entry.txt in this repository holds the text. The program reads it, trims the
trailing newline, checks it against the gate (UTF-8, 1 to 140 characters, not
only whitespace) and writes those same bytes on every run.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.txt")
LIMIT = 140


def excuse() -> str:
    with open(SOURCE, encoding="utf-8") as fh:
        text = fh.read().rstrip("\n")
    if not text.strip() or len(text) > LIMIT:
        raise SystemExit("entry.txt fails the gate: %d characters" % len(text))
    return text


def main() -> int:
    text = excuse()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print("wrote %s (%d characters)" % (path, len(text)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
