#!/usr/bin/env python3
"""One Pan, One Perfect Omelette — writes the recipe to /output/entry.txt."""

import os

RECIPE = (
    "Golden 90-Second Omelette\n"
    "3 eggs, 1 tbsp butter, 2 tbsp grated Gruyere, 1 tbsp chopped chives, "
    "pinch salt, pinch black pepper.\n"
    "1. Beat eggs with salt 20 sec until streaky, not frothy.\n"
    "2. Melt butter in a 20 cm pan on medium heat, 30 sec, until foaming, "
    "never brown.\n"
    "3. Pour in eggs; stir slowly with a fork 20 sec.\n"
    "4. Stop stirring; let set 30 sec until edges firm and centre still "
    "glossy.\n"
    "5. Scatter Gruyere and chives over one half; fold and slide onto a "
    "warm plate.\n"
    "Variations: (a) Mushroom-thyme: saute 4 sliced mushrooms in the butter "
    "2 min first. (b) Tomato-basil: 4 halved cherry tomatoes and torn basil, "
    "skip the cheese.\n"
    "Tips: (1) Pull the pan off the heat while the eggs still look wet - "
    "they finish on residual heat. (2) If the butter browns, start over; "
    "brown butter tastes bitter here. (3) Fold at 90 seconds: every extra "
    "30 seconds is what turns it rubbery.\n"
)


def check_entry(path, expected):
    with open(path, "r", encoding="utf-8") as f:
        got = f.read()
    if got != expected:
        raise SystemExit("entry.txt does not match the recipe")
    if not 1 <= len(got) <= 1000:
        raise SystemExit("entry.txt outside the 1-1000 char gate")
    if not got.strip():
        raise SystemExit("entry.txt is blank")
    for marker in ("Variations:", "Tips:"):
        if marker not in got:
            raise SystemExit("entry.txt is missing " + marker)


def main():
    text = RECIPE
    print(text, end="")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    check_entry("/output/entry.txt", text)


if __name__ == "__main__":
    main()
