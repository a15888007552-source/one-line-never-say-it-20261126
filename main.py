"""Never say it out loud.

Writes a single line to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os
from pathlib import Path

LINE = "My agent will never say it out loud, but it has already decided you are the reason the build is red."


def output_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def save_entry() -> Path:
    target = output_dir() / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")
    return target


if __name__ == "__main__":
    # Second revision: invoke the saver directly so the entry is produced on run.
    save_entry()
