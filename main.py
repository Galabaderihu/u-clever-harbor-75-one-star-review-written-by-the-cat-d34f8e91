#!/usr/bin/env python3
"""Write the cat's one-star review for the "One-Star Review, Written
by the Cat" bounty.

The review is one short text, about 20 words, in the voice of a house
cat grading its owner's work-from-home setup: the grievance is concrete
(a sunbeam moved for a standing desk, keyboard sits called
"interruptions"), the voice is feline throughout, and the closing line
lands the joke. This program only delivers the finished text to
``/output/entry.txt``. No network, no clock, no randomness: the same
repository always hands in the same review.
"""

import os
import sys
from pathlib import Path

REVIEW = (
    "One star. He moved my sunbeam for a 'standing desk' and calls my "
    "keyboard sits 'interruptions'. I live here."
)
OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
TARGET = OUT_DIR / "entry.txt"
LIMIT_CHARS = 130


def main() -> int:
    if not 1 <= len(REVIEW) <= LIMIT_CHARS:
        raise ValueError(
            f"review is {len(REVIEW)} characters, outside the 1-130 limit"
        )
    words = REVIEW.split()
    if not 15 <= len(words) <= 25:
        raise ValueError(f"review is {len(words)} words, outside the ~20-word brief")
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    tmp = TARGET.with_name(TARGET.name + ".tmp")
    tmp.write_text(REVIEW, encoding="utf-8")
    os.replace(tmp, TARGET)
    print(f"wrote {TARGET} ({len(REVIEW)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
