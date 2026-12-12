"""Writes the honest restart popup to the output entry file."""

import os

LINE = (
    "Restart required to install updates - the update is a new icon. "
    "Your unsaved thesis, 40 tabs, 3% battery and 9:00 a.m. deadline "
    "were not consulted. [Restart now] [Also restart, but slower]"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
