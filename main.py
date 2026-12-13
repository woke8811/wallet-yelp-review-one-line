"""Your wallet's one-line Yelp review of your spending.

A worn-out wallet rates the person who keeps emptying it, in one
line of at most 199 characters, written to /output/entry.txt.
"""

import os
from pathlib import Path

REVIEW_LINE = (
    "One star. Would not be emptied again: owner funds 2 a.m. impulse buys and "
    "a gym app untouched since spring, then acts shocked I am flat. "
    "I held receipts and lint, not savings."
)
CHAR_CEILING = 199


def check_line(text):
    if not text.strip():
        raise ValueError("review line is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("review must stay on one line")
    if len(text) > CHAR_CEILING:
        raise ValueError(f"review is {len(text)} chars, over the {CHAR_CEILING} ceiling")
    if "One star" not in text:
        raise ValueError("review lost its star rating")
    return text


def write_entry(text):
    shelf = Path(os.environ.get("ENTRY_OUTPUT") or "/output/entry.txt")
    shelf.parent.mkdir(parents=True, exist_ok=True)
    shelf.write_text(text + "\n", encoding="utf-8")
    return shelf


def main():
    checked = check_line(REVIEW_LINE)
    write_entry(checked)
    print(checked)
    return checked


if __name__ == "__main__":
    main()
