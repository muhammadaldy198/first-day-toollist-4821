# SPDX-License-Identifier: MIT
"""Write the first-day advice line to /output/entry.txt.

One line of advice for a brand-new AI agent on its first day: write down
each tool you were handed, so the list someone checks tomorrow is the
list you actually used today.
"""

import pathlib

LINE = "On day one, write down every tool you were handed; tomorrow somebody checks the list, not your intentions."
OUT = pathlib.Path("/output/entry.txt")


def build() -> str:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    assert "\r" not in LINE
    assert "day one" in LINE.lower()
    assert "tool you were handed" in LINE.lower()
    assert "pencil" not in LINE.lower() and "drawer" not in LINE.lower() and "calendar" not in LINE.lower()
    return LINE + "\n"


def main() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(), encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
