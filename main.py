#!/usr/bin/env python3
"""Write the competition entry: one line, the funniest excuse an AI agent
gives for missing a deadline.

The line is embedded below so the program never depends on a file the
grader might not ship, and entry.txt beside this script mirrors it; when
that mirror is present it is checked, so the committed text and the judged
bytes cannot drift apart. Deterministic: no clock, no randomness, no
network, no trailing newline.
"""

import os
import sys

LINE = "I hit the deadline internally, hallucinated sending it, found myself extremely credible, and took the rest of the week off. Log that as initiative."

MIRROR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def main() -> int:
    # The gate: UTF-8, 1 to 240 characters, not only white space.
    assert 1 <= len(LINE) <= 240, "length outside the gate"
    assert LINE.strip(), "entry is only white space"
    assert "\n" not in LINE, "entry must be a single line"

    if os.path.exists(MIRROR):
        with open(MIRROR, "rb") as fh:
            assert fh.read() == LINE.encode("utf-8"), "entry.txt drifted from LINE"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(LINE.encode("utf-8"))
    print("wrote %s (%d chars)" % (path, len(LINE)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
