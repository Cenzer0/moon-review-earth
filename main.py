#!/usr/bin/env python3
"""Moon's Review of Earth - one line, at most 140 characters.

Writes the line to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
Standard library only, deterministic.
"""

import os

LINE = (
    "Four billion years on, 3/5: gorgeous blue, tides impeccable (mine), "
    "but the tenants stare nightly and once showed up to leave footprints."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Gate: one line, UTF-8, 1..140 characters, not only whitespace.
    assert 1 <= len(LINE) <= 140, "line must be 1..140 characters"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE, "line must be a single line"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
