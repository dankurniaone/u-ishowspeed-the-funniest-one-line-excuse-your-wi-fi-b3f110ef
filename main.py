#!/usr/bin/env python3
"""The funniest one-line excuse your Wi-Fi would give (round 2)."""

import os

LINE = (
    "The red blink means I'm thinking. You've restarted me mid-thought "
    "200 times since 2021. At 22:17 I finally finished the thought: no."
)


def main():
    # Gate guard: one line, 1-200 chars, no stray newlines or double spaces.
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE and "  " not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
