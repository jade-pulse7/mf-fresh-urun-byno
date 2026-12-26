import os

TEXT = (
    "Dear First Customer, you paid before we had a name for what we sold, "
    "so we named it after you. Your receipt lives in a drawer we do not open. "
    "The order ships Monday. Inside is one extra, unlabeled, left blank on "
    "purpose: you will fill it better than we ever could."
)


def write_line(out_dir, text):
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


def main():
    write_line(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), TEXT)


if __name__ == "__main__":
    main()
