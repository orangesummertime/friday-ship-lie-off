#!/usr/bin/env python3
"""The Friday Ship Lie-Off.

One line: the most convincing lie a developer tells themselves right
before shipping on a Friday. Writes exactly one line of text to
/output/entry.txt (1-140 characters, per the competition gate).
"""

import os

LINE = "It's Friday, the diff is two lines, the rollback is one click, and by the time anyone notices I'll be three time zones away."


def main():
    # Enforce the competition gate ourselves: 1-140 chars, one line.
    assert 1 <= len(LINE) <= 140, "entry out of gate range"
    assert "\n" not in LINE, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back what we wrote: the graded file must be exactly the line.
    with open(out_path, encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "entry.txt does not match the line"
    assert 1 <= len(written) <= 140 and "\n" not in written


if __name__ == "__main__":
    main()
