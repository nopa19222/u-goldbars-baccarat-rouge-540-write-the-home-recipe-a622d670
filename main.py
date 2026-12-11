"""Baccarat Rouge 540: Write the Home Recipe.

Writes one DIY inspired-by perfume recipe to /output/entry.txt
(OUTPUT_DIR env var overrides /output). Deterministic: the same
text every run, well inside the 1-1000 character gate.
"""

import os

RECIPE = (
    "Baccarat Rouge 540 - Home Recipe (inspired-by, not the commercial formula)\n"
    "\n"
    "You need a 10 ml dark-glass spray bottle, perfumer's alcohol, and aroma "
    "materials from a perfumery supplier (Perfumer's Apprentice, Pell Wall, "
    "Eden Botanicals): saffron absolute, jasmine sambac absolute, amberwood, "
    "ambergris tincture 3%, fir balsam, cedarwood, sugar-cane absolute, "
    "ambroxan 10%, oakmoss absolute (low-atranol).\n"
    "\n"
    "Blend the concentrate (40 drops = 2 ml), base first: oakmoss 3, fir balsam 4, "
    "cedarwood 6, ambroxan 7, sugar cane 3; then heart: amberwood 6, ambergris 4; "
    "then top: jasmine 5, saffron 2. Swirl as you go.\n"
    "\n"
    "Dilute: add 8 ml perfumer's alcohol for 10 ml at 20% parfum strength. "
    "Cap, shake 30 seconds.\n"
    "\n"
    "Macerate 4 weeks in a cool dark place, shaking daily the first week. Test "
    "at 2 weeks; ready when the saffron sparkle sits over a warm "
    "amber-sugar drydown, with no sharp alcohol edge.\n"
    "\n"
    "Wear: patch-test, then 1-2 sprays on pulse points. Store away from "
    "light and heat; use within 12 months."
)


def main() -> None:
    # Self-check against the competition gate: 1 to 1000 UTF-8
    # characters, not only white space. Fail loudly instead of
    # writing an entry the scorer would reject.
    text = RECIPE.strip()
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} outside 1-1000"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
