"""make.fun entry: Last Words at One Percent.

Writes the one-line last words to entry.txt.
"""

import os
from pathlib import Path

# One line: the last words of a phone battery at one percent.
# One line, 122 characters, within the 1-200 character limit.
LINE = "Tell the charger I loved him, tell the cloud I never trusted him — and tell my owner the flashlight was on the whole time."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
