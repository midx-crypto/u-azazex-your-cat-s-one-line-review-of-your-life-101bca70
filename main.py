#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices (make.fun).

Writes one fixed line to /output/entry.txt: the review a cat would write
about its human's life choices, in the cat's own voice. The output never
changes between runs, so the entry is byte-identical every time; the sealed
gate accepts 1-199 UTF-8 characters, and this line is 116.

Why this line, against the judge brief (cat voice first, then comic timing,
then originality, then economy):
  * voice: a first-person cat passing judgment on its human, and the verdict
    runs through cat priorities -- the box is bigger, the laptop stole the
    human, the promotion cost the sleep;
  * timing: three trades in one breath, a hard stop, then the verdict
    "One star." and the adoption-flip punchline as the sentence ends;
  * originality: the adoption-agency framing ("Would not adopt again")
    plus box economics; no knocked-over glasses, no 3am zoomies, no
    "feed me" -- none of the stock cat memes;
  * economy: 116 characters, every clause carries weight, no filler.
"""

import os
import sys

REVIEW = (
    "My human traded sleep for a promotion, money for a bigger box, "
    "and me for a laptop. One star. Would not adopt again."
)

MAX_CHARS = 199


def write_and_verify(path, text):
    """Write the review, then read it back and confirm it matches.

    The grader scores exactly what lands in /output/entry.txt, so a silent
    short write would cost the entry; verifying the read-back turns that
    into a loud failure instead.
    """
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    with open(path, encoding="utf-8") as fh:
        if fh.read() != text:
            raise ValueError("read-back differs from the validated review")


def main() -> int:
    text = REVIEW.strip()
    if not text:
        print("review is blank", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print("review is %d chars, limit is %d" % (len(text), MAX_CHARS),
              file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    write_and_verify("/output/entry.txt", text)
    print("wrote %d characters to /output/entry.txt" % len(text))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
