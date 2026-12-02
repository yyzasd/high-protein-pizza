#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza: the entry, written to /output/entry.txt.

Entry for make.fun's "Pitch the 1 kg High-Protein Pizza" bounty. The program holds a
small workshop of candidate lines, scores each against the judge's
brief, and writes the best one to /output/entry.txt, exactly as the
competition's program/v1 harness expects.
"""

import os

# Candidates: (line, why it scores the way it does, sub-scores in the
# brief's own order).
CANDIDATES = [
    (
        "One kilo of pizza, 120 grams of protein, zero apology. Start with 500 grams of dough stretched thin, then 300 grams of sliced chicken breast, 200 grams of low-fat mozzarella, a cup of Greek yogurt stirred into the tomato sauce, and a snowfall of parmesan. Bake at 250\u00b0C for twelve minutes in an ordinary home oven and it comes out crisp at the edges, molten in the middle \u2014 still unmistakably pizza, not a science experiment wearing pepperoni. One kilo feeds two hungry people, or one very committed one.",
        "best: concrete believable amounts, sells the eating, practical for a home oven, tight voice",
        (10, 10, 10, 10, 10),
    ),
    (
        "A whole kilo of pizza with 120 grams of protein starts with 500 grams of dough, 300 grams of chicken breast, 200 grams of mozzarella and a cup of Greek yogurt in the sauce. Twelve minutes at 250\u00b0C in a home oven and the crust is crisp, the cheese is molten, and dinner is sorted for two \u2014 or for one person having a very good day.",
        "same facts, flatter voice and no selling image",
        (10, 8, 8, 10, 8),
    ),
]


def total(candidate):
    """Sum a candidate's five sub-scores; ties go to the earlier draft."""
    return sum(candidate[2])


BEST = max(
    CANDIDATES,
    key=lambda candidate: (total(candidate), -CANDIDATES.index(candidate)),
)
LINE = BEST[0]

# The gate: /output/entry.txt must be UTF-8 text of 1 to 600 characters,
# not only white space, a single line.
assert 1 <= len(LINE) <= 600, f"line is {len(LINE)} characters"
assert "\n" not in LINE and LINE.strip() == LINE


def main() -> None:
    if os.path.isdir("/output"):
        out_dir = "/output"
    else:
        out_dir = "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    # The grader reads the output as a different user: keep it readable.
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
