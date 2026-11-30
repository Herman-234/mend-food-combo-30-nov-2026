#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line.

make.fun bounty: u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870
Writes one line (1-199 chars) defending a strange food pairing to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os
import sys

# --- Three candidate lines (micro one-liner weapon: write 3, pick 1) ---
# A: "Kerupuk dunked in hot Milo goes soggy in exactly four seconds, the
#    chocolate turns salty-sweet, and my grandmother -- who raised me on
#    this -- still insists it's breakfast, not a dare."
# B: "I put sambal on vanilla ice cream because the cold numbs the burn
#    just long enough for the chili's fruitiness to show up, and suddenly
#    dessert tastes like it has a plot twist."
# C: "Cold leftover rice with warm condensed milk sounds wrong until the
#    grains drink the sweetness and turn into poor-man's rice pudding -- my
#    2 a.m. snack since I was nine, and I've never once regretted it."
#
# PICKED: A. Most original (kerupuk + hot Milo is a real Indonesian combo
# no other entrant will have), concrete texture change with an exact
# timing ("four seconds"), a memory anchor (grandmother), and a punchy
# closer ("breakfast, not a dare") that argues the case instead of just
# naming the pairing.

LINE = (
    "Kerupuk dunked in hot Milo goes soggy in exactly four seconds, "
    "the chocolate turns salty-sweet, and my grandmother \u2014 who raised "
    "me on this \u2014 still insists it's breakfast, not a dare."
)


def pick_output_dir():
    """Return a writable output dir: $MAKEFUN_OUTPUT_DIR, /output, ./output."""
    for candidate in (os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output", "./output"):
        if not candidate:
            continue
        try:
            os.makedirs(candidate, exist_ok=True)
            probe = os.path.join(candidate, ".write_test")
            with open(probe, "w", encoding="utf-8") as fh:
                fh.write("ok")
            os.remove(probe)
            return candidate
        except OSError:
            continue
    return "./output"


def main():
    text = LINE.strip()
    if not 1 <= len(text) <= 199:
        print("entry is %d chars; gate needs 1-199" % len(text), file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    out_dir = pick_output_dir()
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print("wrote %d chars to %s" % (len(text), path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
