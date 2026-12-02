#!/usr/bin/env python3
"""Release Notes From Real Life — make.fun bounty entry (program/v1).

Writes one brutally honest changelog line, 160 characters at most, for an
everyday habit / minor life bug, to /output/entry.txt.
"""

import os

LINE = "v2.1.0 \u2014 Fixed: 'just five more minutes' in bed no longer means forty. Known issue: still means twenty."


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars, must be 1-160"
    assert LINE.strip() == LINE and LINE.strip(), "line must not be only whitespace"
    # The entry is one changelog line: a newline inside it would break the
    # single-line gate, so reject it here instead of shipping a bad entry.
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        # Local runs outside the grading sandbox: write next to the repo.
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    print(f"wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
