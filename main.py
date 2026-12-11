#!/usr/bin/env python3
"""Brown-butter palm-sugar donuts, in at most 1000 characters.

Entry for make.fun's "Donut Duel: Recipes Go Head to Head".
Writes the recipe to /output/entry.txt. Pure Python 3.13
standard library, no network, byte-identical every run.

Design notes: a tangzhong (25g flour cooked in 125g milk)
keeps the crumb pillowy for hours; total flour 350g against
225g milk plus a 50g egg is a soft but kneadable dough, and
45g butter, 50g sugar and 7g instant yeast (2% of flour)
give a light, rich ring that fries through at 175C in about
a minute a side. The glaze is brown butter with palm sugar
(gula aren) and a pinch of salt: toffee-like, not just sweet,
and dark brown sugar stands in anywhere gula aren is scarce.
Every step a beginner could guess at carries a cue instead:
pudding-thick, windowpane-thin, doubled, the fingertip dent,
deep golden, glossy.
"""

import os

RECIPE = (
    "Brown-Butter Palm-Sugar Donuts (12)\n"
    "Tangzhong: whisk 25g bread flour + 125g milk, cook stirring "
    "to 65\u00b0C/149\u00b0F, pudding-thick; cool 10 min.\n"
    "Dough: 325g bread flour, 50g sugar, 7g instant yeast, 5g "
    "salt, 1 egg (50g), 100g warm milk (38\u00b0C), the tangzhong, "
    "45g soft butter. Mix all but butter 3 min; add butter, knead "
    "8-10 min till smooth, elastic, windowpane-thin without "
    "tearing. Cover, rise 60-75 min at 24-27\u00b0C till doubled.\n"
    "Roll 1.5cm thick on floured counter; cut 12 rings (8cm "
    "cutter, 3cm hole). On floured parchment, cover, proof 30-40 "
    "min till puffy: a fingertip dent springs back slowly, "
    "leaving a slight mark.\n"
    "Heat 1L neutral oil in a pot to 175\u00b0C/350\u00b0F. Fry 3-4 "
    "at once, 60-75 sec/side, deep golden; hold oil 170-180\u00b0C "
    "(cooler=greasy, hotter=raw centre). Drain on rack 2 min.\n"
    "Glaze: brown 60g butter till nutty; whisk in 80g grated palm "
    "sugar (gula aren or dark brown sugar), 2 tbsp milk, 1/4 tsp "
    "salt; simmer 1 min, glossy. Dip warm tops; set 5 min. "
    "Pillowy, toffee-like, faintly salty."
)

MAX_CHARS = 1000
OUTPUT_PATH = "/output/entry.txt"


def validate_recipe(text):
    """Refuse to write anything the bounty gate would reject."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("recipe must be 1-%d characters" % MAX_CHARS)
    if not text.strip():
        raise ValueError("recipe must not be only white space")
    if "\r" in text or "  " in text or text != text.strip():
        raise ValueError("recipe must have clean spacing")
    # The brief asks for amounts, times, temperatures and a glaze;
    # check the load-bearing ones are present before writing.
    for marker in ("325g bread flour", "7g instant yeast",
                   "175\u00b0C/350\u00b0F", "60-75 sec/side",
                   "proof 30-40", "Glaze:", "gula aren"):
        if marker not in text:
            raise ValueError("recipe is missing %r" % marker)
    text.encode("utf-8")  # gate requires UTF-8 text
    return text


def main():
    recipe = validate_recipe(RECIPE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(recipe)


if __name__ == "__main__":
    main()
