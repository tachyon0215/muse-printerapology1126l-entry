#!/usr/bin/env python3
"""A printer says sorry, in its own voice, for the make.fun apology sprint.

Competition: u-eager-stork-81-9647-the-printer-apology-60229153

Three apologies were drafted for this desk-side machine:

  * A jam apology blaming stapled, coffee-soaked pages and thin toner.
  * A blank-page apology about being ordered to produce colour from
    an empty cartridge.
  * A runaway-copies apology about a colleague who pressed Print and
    walked away from the panic that followed.

The blank-page draft won the comparison. It is unmistakably a printer
speaking to its office, its complaint rests on a real daily insult
(colour demanded, no ink supplied), and its closing accusation --
that the machine was blamed for not inventing blue -- arrives last,
where the judge brief wants the punch. The jam draft is truthful but
familiar; the copies draft is lively yet thinner on printer suffering.

This module holds the winning sentence in one place and, when run,
writes it out exactly, byte for byte, every time. No clock, no random
source and no network call can change the result between runs.
"""

import os
from pathlib import Path

# The apology itself, without its trailing newline.
APOLOGY_LINE = (
    "Sorry for the blank sheets - you ordered colour from an empty "
    "cartridge and blamed me for not inventing blue."
)

# What actually lands on disk.
FILE_CONTENTS = APOLOGY_LINE + "\n"

# The competition gate: 1 to 120 characters before the newline.
MAX_CHARS = 120


def check_apology(text: str) -> None:
    """Raise ValueError if *text* would fail the gate or read badly."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("apology length is outside 1..120 characters")
    if text != text.strip():
        raise ValueError("apology has stray leading or trailing space")
    if not text.lower().startswith("sorry"):
        raise ValueError("the note must open as an apology")
    if "\n" in text or "\r" in text:
        raise ValueError("the apology must stay on a single line")
    if "  " in text:
        raise ValueError("double spaces waste the character budget")


def main() -> None:
    """Check the line, then write entry.txt under the output folder."""
    check_apology(APOLOGY_LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(FILE_CONTENTS.encode("utf-8"))


if __name__ == "__main__":
    main()
