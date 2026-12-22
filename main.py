#!/usr/bin/env python3
"""Printer excuse entry, told in the printer's own voice.

Construction notes:
- First person is essential: the machine is confessing, not being
  blamed, so the jam becomes a deliberate act with a motive.
- Page 47 is specific enough to feel real (deep into a thesis,
  far too late to reprint calmly) without needing explanation.
- The motive is petty and human: the acknowledgements thanked
  every person by name and omitted the one machine that printed
  the whole document at 3 a.m.
- "the machine printing it" keeps the printer anonymous in the
  very sentence where it demands credit, which sharpens the joke.

The script assembles the confession from page, grievance and
timestamp parts, enforces the gate (single line, <=160 chars),
and writes entry.txt to $MAKEFUN_OUTPUT_DIR, falling back to
/output when the variable is unset or blank.
"""

import os
import sys
from typing import NamedTuple

CHAR_LIMIT = 160  # competition gate: one line, at most 160 characters


class Confession(NamedTuple):
    page: int
    document: str
    grievance: str
    hour: str

    def text(self) -> str:
        return (
            f"I jammed on page {self.page} of your {self.document} "
            f"because the acknowledgements thanked everyone except "
            f"the machine printing it at {self.hour}."
        )


ENTRY = Confession(
    page=47,
    document="thesis",
    grievance="thanked everyone except the machine",
    hour="3 a.m",
)


def enforce_gate(line: str) -> str:
    if line.count("\n") or line.count("\r"):
        raise SystemExit("confession must be one line")
    if len(line) > CHAR_LIMIT:
        raise SystemExit(f"confession is {len(line)} chars over {CHAR_LIMIT}")
    if not line:
        raise SystemExit("confession is empty")
    return line


def destination() -> str:
    folder = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip() or "/output"
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def main() -> int:
    line = enforce_gate(ENTRY.text())
    path = destination()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    print(f"entry.txt written: {len(line)}/{CHAR_LIMIT} chars")
    return 0


if __name__ == "__main__":
    sys.exit(main())
