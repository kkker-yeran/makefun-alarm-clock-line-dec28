#!/usr/bin/env python3
"""Write the one line said to a morning alarm clock."""

import argparse
from pathlib import Path

LINE = (
    "Snooze. Again. We both know I'm not getting up, "
    "I'm just scheduling my next disappointment in nine minutes."
)


def check(text):
    assert text.isascii(), "entry must be ASCII"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert 1 <= len(text) <= 160, "entry must be 1-160 characters"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", default="/output/entry.txt")
    args = parser.parse_args()

    check(LINE)
    destination = Path(args.output)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(LINE + "\n", encoding="ascii")
    print(LINE)


if __name__ == "__main__":
    main()
