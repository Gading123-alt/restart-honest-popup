import os

LINE = (
    "Restart in 10 minutes to move the Settings icon 4 pixels. Your 47 "
    "unsaved tabs, half-written email, and 9:30 call were not consulted. "
    "Snooze is decorative. It has been since 2019."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
