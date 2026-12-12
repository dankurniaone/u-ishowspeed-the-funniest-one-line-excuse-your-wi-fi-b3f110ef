import os

LINE = (
    "At 21:47 you were clinging to me at one bar from the garden shed, "
    "so I let go. Come inside. The couch misses you and so does your posture."
)


def main():
    assert 1 <= len(LINE) <= 200 and LINE.strip() and "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
