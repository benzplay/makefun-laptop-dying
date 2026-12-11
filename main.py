#!/usr/bin/env python3
"""The Funniest One-Line Thing Your Laptop Said Before Dying.

Gate: /output/entry.txt is UTF-8 text of 1 to 120 characters.
The joke gives the laptop a resigned employee's voice instead of
the stock charger plea: 47 open tabs and the owner's 2 a.m.
decisions are the real cause of death, and 1% battery is framed
as a resignation, not a tragedy. Short, specific, first-read.
Stdlib only; writes to $MAKEFUN_OUTPUT_DIR/entry.txt and prints.
Revision after the first gate test: local run wrote 84 chars
including the newline, inside the 120 cap, so the wording
ships exactly as written.
"""

import os

LINE = "After 47 open tabs and your 2 a.m. decisions, 1% isn't death — it's my resignation."
assert 1 <= len(LINE) <= 120, len(LINE)
assert "\n" not in LINE


def main() -> None:
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
