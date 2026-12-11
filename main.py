import os

LINE = "Your session has expired. Even this error message has forgotten who you were."


def main():
    text = LINE.strip()
    if not 1 <= len(text) <= 120:
        raise ValueError("line length must be between 1 and 120")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
