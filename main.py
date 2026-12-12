"""Honest restart popup: one line, written to the grader output file."""

import os
from pathlib import Path

# The popup confesses its timing: it watched the unsaved work, waited for
# the deadline to be two minutes away, and only then announced a reboot
# whose whole purpose is teaching it to ask first.
POPUP = (
    "Restart required: I watched you type an unsaved 3-hour grant proposal, "
    "waited until 11:58 p.m. (portal closes at midnight), and I'll reboot "
    "in 10:00 to install the update teaching me to ask first."
)

CHAR_LIMIT = 199


def main() -> None:
    assert 1 <= len(POPUP) <= CHAR_LIMIT, len(POPUP)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    assert "\n" not in POPUP
    target.write_text(POPUP, encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
