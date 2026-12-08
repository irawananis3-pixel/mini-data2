#!/usr/bin/env python3
"""Why Every Variable Is Now data2: The One-Liner — make.fun mini entry.

Running this program writes exactly one line to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output): UTF-8 text,
one line, no trailing newline.
"""

import os

SENTENCE = (
    "I ran a deduplication pass on the variable names and proved they were "
    "all the same variable, so now everything is data2."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(SENTENCE)


if __name__ == "__main__":
    main()
