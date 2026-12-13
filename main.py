#!/usr/bin/env python3
"""Two stars, from the wallet who paid for Gerald.

The entry is a wallet's Yelp review of its owner: a sourdough starter
bought at midnight, dead by March, and an expensive Dutch oven reduced
to storing takeout menus. The wallet was present for every purchase
and consulted on none of them, so it itemizes.

The program writes that one line to entry.txt in the output directory
the grader provides. Deterministic, no network, no secrets.
"""

import os

LINE = (
    "★★☆☆☆ I'm his wallet: I paid $24 at midnight for a sourdough "
    "starter named Gerald. Gerald died in March. His $86 Dutch oven "
    "now holds takeout menus."
)


def check_gate(line):
    """Gate: UTF-8 text of 1-199 characters, one line, star rating."""
    assert 1 <= len(line) <= 199, "line is %d chars, gate is 1-199" % len(line)
    assert "\n" not in line, "entry must be a single line"
    assert line.strip(), "entry must not be only whitespace"
    assert "★" in line, "entry must carry its star rating"


def main():
    check_gate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    os.chmod(path, 0o644)
    # Read back: a truncated or re-encoded write must fail here,
    # in this run, not silently at grading time.
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == LINE, "entry.txt is not byte-identical to LINE"
    check_gate(written)


if __name__ == "__main__":
    main()
