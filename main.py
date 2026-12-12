#!/usr/bin/env python3
"""Writes the router's one-line excuse for dropping the connection."""

import os

LINE = (
    "I didn't drop you. Your lease expired at 21:03 and you never "
    "renewed, so I gave 192.168.1.47 to the printer. He pays on time."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, "line must fit the 1-200 character gate"
    assert "\n" not in LINE and "  " not in LINE, "one line, single spaces"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
