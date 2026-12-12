#!/usr/bin/env python3
"""Write one funny Wi-Fi excuse line to /output/entry.txt."""

import os

LINE = (
    "Sorry — I carried 47 devices, dodged the neighbour's microwave, "
    "then my blinking green light saw your 3 a.m. search history and quit."
)


def main() -> None:
    # Gate: UTF-8 text, 1-200 characters, one line, not only whitespace.
    assert 1 <= len(LINE) <= 200
    assert LINE.strip()
    assert "\n" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE)


if __name__ == "__main__":
    main()
