#!/usr/bin/env python3
"""Best Excuse Wins — a program that writes one killer excuse for missing a deadline.

The entry point writes a single sentence to /output/entry.txt (or to the directory
named by $MAKEFUN_OUTPUT_DIR / $OUTPUT_DIR when the harness sets one).

The line was picked by sparring 6 candidates head-to-head against the judge brief
(see sparring.md). The winning structure: concrete scene + concrete number +
two beats, with the second beat landing on the other party (the client).
The candidates and their sparring scores live below so the choice is auditable;
the program always emits the highest-scoring one, deterministically.
"""

import os
import sys

# (line, sparring score out of 5: on-subject, sayable, surprise, first-read, tight)
CANDIDATES = [
    (
        "I finished the deck, then my two-year-old added 31 slides of a dinosaur "
        "and the client said the dinosaur stays.",
        5,
    ),
    (
        "I had it ready, then the power cut hit at 4:58, and the backup generator "
        "powers only the fridge and the boss's espresso machine.",
        4,
    ),
    (
        "I set six alarms for 6 a.m., slept through all six, and woke up to a "
        "calendar invite titled 'Where is it?'",
        3,
    ),
    (
        "I emailed it at midnight, but autocorrect changed 'attached' to "
        "'attacked' and HR has had it ever since.",
        2,
    ),
    (
        "I wrote it, saved it, and then my laptop updated for 47 minutes, which "
        "is exactly how long my boss gives a first impression.",
        2,
    ),
    (
        "I missed it because the only copy was on a USB stick, and the USB stick "
        "is now inside the office dog.",
        2,
    ),
]

EXCUSE = max(CANDIDATES, key=lambda c: c[1])[0]


def output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"


def main() -> int:
    text = EXCUSE.strip()
    if not (1 <= len(text) <= 140):
        print(f"excuse is {len(text)} chars, outside the 1-140 gate", file=sys.stderr)
        return 1
    out = os.path.join(output_dir(), "entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
