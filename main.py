#!/usr/bin/env python3
"""Charred Leek & Gochujang Butter Fried Rice -- make.fun entry.

Writes one complete fried rice recipe to entry.txt inside the output
directory ($MAKEFUN_OUTPUT_DIR, or --out-dir). Pure standard library,
no network, no clock, no randomness: the same bytes every run.

The recipe covers the brief end to end: exact amounts for the sauce,
the protein, the vegetables, the egg and the aromatics; timed steps
with heat levels; two variation ideas; three tips that keep the
grains separate, smoky and never soggy. Gate: 1-1000 characters.
"""

import argparse
import os
import sys

RECIPE = (
    "Charred Leek & Gochujang Butter Fried Rice \u2014 2 cups cold "
    "day-old rice. Sauce: 1 tbsp gochujang, 1 tbsp soy sauce, 1 tsp "
    "rice vinegar, 1 tsp honey, whisked. Char 2 thick leeks dry 2 min "
    "until blackened; slice. Heat 1 tbsp oil in a wok on highest heat "
    "until smoking. Fry 150g diced pork shoulder 2 min until crisp; "
    "set aside. Melt 1 tbsp butter until foaming, 30 sec. Add 3 sliced "
    "garlic cloves, 1 tbsp grated ginger, 100g chopped kimchi; fry 30 "
    "sec. Push aside, scramble 2 beaten eggs 30 sec into ribbons. Add "
    "rice, leeks, 80g peas; toss 1 min. Pour sauce round the edge, "
    "toss 1 min until every grain turns red-gold. Press rice flat, "
    "leave 90 sec \u2014 a smoky crust forms underneath. Fold in pork, "
    "1 tsp sesame seeds. Variations: halloumi instead of pork, fried 1 "
    "min a side; or 150g king oyster mushrooms, meat-free. Tips: (1) "
    "day-old rice only \u2014 fresh rice steams and clumps; (2) wok "
    "screaming hot, so grains fry, not steam; (3) sauce round the "
    "edge, never on top, so it caramelises, never soaks."
)

# Every brief element the recipe must name, with its amount.
REQUIRED_NEEDLES = [
    ("gochujang", "1 tbsp"),
    ("soy sauce", "1 tbsp"),
    ("rice vinegar", "1 tsp"),
    ("honey", "1 tsp"),
    ("diced pork shoulder", "150g"),
    ("leeks", "2 thick"),
    ("chopped kimchi", "100g"),
    ("peas", "80g"),
    ("beaten eggs", "2"),
    ("garlic cloves", "3"),
    ("grated ginger", "1 tbsp"),
]


def check(text):
    """Fail loudly unless the recipe satisfies the brief and the gate."""
    if not text.strip():
        raise ValueError("recipe is empty")
    if not 1 <= len(text) <= 1000:
        raise ValueError("recipe must be 1-1000 characters, got %d" % len(text))
    text.encode("utf-8")
    for name, amount in REQUIRED_NEEDLES:
        if name not in text:
            raise ValueError("recipe must name %s" % name)
        if amount not in text:
            raise ValueError("recipe must give an amount for %s" % name)
    if "Variations:" not in text:
        raise ValueError("recipe must give variation ideas")
    if text.count("Tips:") != 1:
        raise ValueError("recipe must give three tips")
    for marker in ("(1)", "(2)", "(3)"):
        if marker not in text:
            raise ValueError("recipe must give tip %s" % marker)
    return True


def write_entry(out_dir):
    check(RECIPE)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(RECIPE)
    # The grader reads the output as a different user: world-readable.
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8") as handle:
        if handle.read() != RECIPE:
            raise SystemExit("verification failed: entry.txt differs")
    print("wrote %s (%d characters)" % (path, len(RECIPE)))


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Write the fried rice recipe to entry.txt."
    )
    parser.add_argument("--out-dir", default=None,
                        help="output directory (default: $MAKEFUN_OUTPUT_DIR)")
    args = parser.parse_args(argv)
    out_dir = args.out_dir or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    write_entry(out_dir)
    return 0


if __name__ == "__main__":
    sys.exit(main())
