#!/usr/bin/env python3
"""The Funniest Thing Your Washing Machine Would Say.

One short first-person line from the machine, written to
$MAKEFUN_OUTPUT_DIR/entry.txt (the grader's /output) and printed to stdout.

Entry for make.fun bounty u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3.
Deterministic: the same fixed line, byte for byte, on every run.
"""

import os
import sys

LINE = (
    "I didn't lose your sock \u2014 I promoted it. "
    "It runs the lint trap now, and honestly, "
    "it manages the place better than you do."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    sys.stdout.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
