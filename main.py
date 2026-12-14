import os

LINE = (
    "I rang at 7, you threw me in the laundry basket, and I've been "
    "beeping at your gym shorts for three hours — they also won't get up."
)


def main():
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
