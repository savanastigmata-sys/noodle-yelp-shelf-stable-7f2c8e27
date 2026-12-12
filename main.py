import os

LINE = (
    "★☆☆☆☆ I expired in March, yet at 2:11 a.m. he boiled me beside his "
    "untouched 6 a.m. gym bag and called us 'both past our prime.' "
    "Sir, one of us was shelf-stable."
)


def main():
    assert 1 <= len(LINE) <= 199
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
