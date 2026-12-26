#!/usr/bin/env python3
"""Battery at 12 Percent: The Funniest One-Line Excuse.

One line is the whole entry, so the program stays deliberately
plain: a constant, a gate self-check, and one UTF-8 write. All
the effort went into the sentence itself.

Why this angle: most excuses for dying at 12% are lists of drains
(max brightness, forty tabs, flashlight in a pocket) or a stock
"you should have charged me." Both are worn smooth. This line
instead treats the 12 as a 12-step program, which buys three
puns in one breath -- the twelve steps, a battery admitting it
is literally powerless, and surrendering to a "higher power"
that turns out to be the charger. The turn blames the owner,
who left that charger plugged in at home, and the final word
"genius" lands a smug jab instead of trailing off on a
location. (First test draft ended "...plugged in at home,
alone." -- "alone" was ambiguous and "finished" slowed the
setup, so both were cut in favour of the faster, ruder ending.)

Voice matters too: first person, smug rather than pleading, as
if quitting at 12% were a recovery milestone the battery is
proud of. Length sits in the upper part of the 1-140 gate only
because every clause carries a pun or the turn; nothing is
padding. No randomness, clock, or network: the grader runs the
program twice and both runs must write identical bytes, with no
trailing newline, so the judge reads exactly the line.
"""

import os
import sys

# The entry itself, kept as one literal so it can be counted and
# argued about at a glance, with no string building in between.
LINE = (
    "I did all 12 steps, admitted I'm powerless, and surrendered to a "
    "higher power — shame yours is plugged in at home, genius."
)


def output_path() -> str:
    """Where entry.txt belongs: the harness dir, else /output."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(directory, "entry.txt")


def main() -> int:
    # Gate self-check: UTF-8 text, 1 to 140 characters, not blank.
    # Failing loudly beats shipping an invalid entry the gate
    # would score zero without ever showing it to the judge.
    if not (1 <= len(LINE) <= 140) or not LINE.strip():
        print(f"line length {len(LINE)} outside 1..140", file=sys.stderr)
        return 1

    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    print(f"wrote {len(LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
