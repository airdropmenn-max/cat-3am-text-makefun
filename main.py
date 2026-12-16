import os

TEXT = "3:11 a.m. the bedroom door was closed for 11 minutes. filed under abandonment. open it and i'll downgrade to betrayal."


def main():
    # One line, no trailing newline: the cat files grievances, not whitespace.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
