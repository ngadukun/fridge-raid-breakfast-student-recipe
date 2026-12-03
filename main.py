"""Fridge Raid Breakfast: a 10-minute, high-protein student breakfast.

One pan, one hob, basic fridge ingredients. Prints the recipe to stdout
and writes the exact same bytes to entry.txt in MAKEFUN_OUTPUT_DIR
(falling back to an output/ directory next to this script).
"""

import os
import sys

ENTRY = """Golden Pan Oats & Eggs

Ingredients: 2 eggs, 40g oats, 100g Greek yogurt, 1 slice bread, a handful of frozen spinach, salt, pepper, chilli flakes, a little oil.
1. Heat the oil in a pan on medium heat.
2. Whisk the eggs, oats and a pinch of salt.
3. Pour into the pan and scatter the spinach on top.
4. Cook 2 minutes until golden underneath, flip, cook 1 minute more until set.
5. Slide onto the toast with the yogurt on the side.
Protein: about 28g per serving. Ready in 10 minutes.
"""


def main():
    sys.stdout.write(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "output"
        )
    os.makedirs(out_dir, exist_ok=True)
    with open(
        os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline=""
    ) as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
