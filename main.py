#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza: the entry, written to /output/entry.txt.

Entry for make.fun's "Pitch the 1 kg High-Protein Pizza" bounty. The program
holds a small workshop of candidate lines, scores each against the judge's
brief (in the brief's own order: 1) stays on the 1 kg high-protein pizza
throughout, 2) protein made concrete with believable ingredients and amounts,
3) sells the eating, 4) practical for an ordinary home cook, 5) tight and
vivid pitch), and writes the best one to /output/entry.txt, exactly as the
competition's program/v1 harness expects.

The recipe facts the pitch must carry: a whole kilo of pizza, 120 grams of
protein, 500 grams of dough, 300 grams of sliced chicken breast, 200 grams of
low-fat mozzarella, a cup of Greek yogurt in the tomato sauce, parmesan on
top, baked 12 minutes at 250 C in an ordinary home oven.
"""

import os

# Candidates: (line, why it scores the way it does, sub-scores in the
# brief's own order: subject, protein concreteness, appetite appeal,
# practicality, tight vivid voice).
CANDIDATES = [
    (
        "A kilo of pizza that actually earns its protein badge: 120 grams of it. Stretch 500 grams of dough thin, layer 300 grams of sliced chicken breast and 200 grams of low-fat mozzarella over tomato sauce whisked with a cup of Greek yogurt, then shower it with parmesan. Twelve minutes at 250\u00b0C in a home oven and the edges go crisp, the middle stays molten, and the whole kilo lands on the table still tasting like pizza \u2014 the kind two hungry people demolish, or one very determined cook claims alone.",
        "best: every number present and believable, crisp/molten eating image, home-oven practical, confident voice",
        (10, 10, 10, 10, 9),
    ),
    (
        "One kilo, 120 grams of protein, and not a single sad diet bite. Thin-stretched 500 grams of dough, 300 grams of sliced chicken breast, 200 grams of low-fat mozzarella, tomato sauce enriched with a cup of Greek yogurt, and parmesan over the top. Twelve minutes at 250\u00b0C in your home oven: crackling edges, bubbling cheese, a slice that pulls. Bake it tonight \u2014 it feeds two, or one person who skipped lunch on purpose.",
        "strong appetite appeal and voice, but protein math is asserted more than shown",
        (10, 9, 10, 10, 9),
    ),
    (
        "This is a kilo of pizza that hides 120 grams of protein in plain sight. 500 grams of dough stretched thin, 300 grams of chicken breast, 200 grams of low-fat mozzarella, and a cup of Greek yogurt folded into the tomato sauce for tang and extra protein, finished with parmesan. Twelve minutes at 250\u00b0C in an ordinary oven gives you a blistered, golden crust and cheese that stretches for days. One kilo, two happy people \u2014 or one, no judgement.",
        "warm and vivid; dropping the gym joke keeps it tight without losing charm",
        (10, 10, 9, 10, 10),
    ),
    (
        "Stop choosing between pizza night and protein goals: this kilo delivers 120 grams. Roll 500 grams of dough thin, top with 300 grams of sliced chicken breast and 200 grams of low-fat mozzarella, stir a cup of Greek yogurt into the tomato sauce, and dust with parmesan. Bake twelve minutes at 250\u00b0C in a home oven until the crust crackles and the cheese bubbles. It feeds two hungry people \u2014 or one, if nobody is watching.",
        "clear and practical, but the opening is a slogan rather than the pizza itself",
        (9, 10, 8, 10, 9),
    ),
    (
        "Imagine a whole kilo of pizza \u2014 crisp-edged, cheese-pulling, unmistakably pizza \u2014 carrying 120 grams of protein. The trick is honest arithmetic: 500 grams of dough, 300 grams of sliced chicken breast, 200 grams of low-fat mozzarella, and a cup of Greek yogurt whisked into the sauce, parmesan on top. Twelve minutes at 250\u00b0C in a home oven and it is done. No powders, no compromise, just dinner for two \u2014 or one very hungry cook.",
        "vivid and concrete, but opens with imagination instead of the recipe itself",
        (9, 10, 10, 10, 8),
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
