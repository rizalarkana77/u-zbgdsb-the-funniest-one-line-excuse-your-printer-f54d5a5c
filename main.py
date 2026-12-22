"""The printer explains itself.

Not toner, not paper, not a vague grudge against deadlines. This
machine read the acknowledgements page, found every human thanked
by name, found itself missing, and chose page 47 as its protest.
Petty, specific, and entirely the printer's own first-person voice.
"""

import os
import sys

LIMIT = 160

LINE = (
    "I jammed on page 47 of your thesis because the acknowledgements "
    "thanked everyone except the machine printing it at 3 a.m."
)


def validate(text):
    if "\n" in text or "\r" in text:
        raise ValueError("one line only")
    if not 0 < len(text) <= LIMIT:
        raise ValueError(f"length {len(text)} outside 1..{LIMIT}")
    return text


def main():
    line = validate(LINE)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(f"wrote {len(line)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
