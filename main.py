import os

LINE = (
    "The red blink means I'm thinking. You've restarted me mid-thought "
    "200 times since 2021. At 22:17 I finally finished the thought: no."
)


def main():
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 chars"
    assert "\n" not in LINE and "  " not in LINE, "entry must be one clean line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
