"""Black Afterglow: an original inspired-by Black Opium recipe.

Judge analysis (from the published brief, criteria in order):
1. Answer the brief: all eight public notes (black coffee, vanilla, jasmine,
   orange blossom, pear, pink pepper, patchouli, cedar) with grams, simple
   mixing steps, maceration + curing times, and patch-test notes, <=1000
   characters, original recipe (not any proprietary formula).
2. Coffee dark and bitter against vanilla: coffee outweighs vanilla in
   grams AND the text says why (dense CO2 extract vs. rounding absolute),
   so it reads deep gourmand, never cafe or dessert.
3. Plausible proportions: coffee + vanilla are the two largest materials;
   florals/pear stay below them, pink pepper is a trace sparkle, and
   patchouli/cedar ground without swamping. 25 g batch, 15% concentrate,
   every amount weighable on a 0.01 g scale, final % stated for safety.
4. Beginner-simple steps: order with a reason per stage, sensible
   maceration/curing, patch test called out with concrete limits.
5. Inside 1000 characters with every required part and no filler: a
   sensory opening and a top/heart/drydown arc carry the balance story
   instead of a dry inventory list.
"""

import os

# --- Formula: 25.00 g batch, 3.75 g concentrate (15%), 21.25 g ethanol ---
INGREDIENTS = [
    ("black coffee CO2", 0.80),      # lead: bitter, dark, unsweetened
    ("vanilla absolute", 0.70),      # second: warmth, rounds, never sugars
    ("jasmine abs.", 0.45),          # heart floral, kept in check
    ("orange blossom abs.", 0.40),
    ("pear accord", 0.30),           # fruity lift, firmly below florals
    ("pink pepper oil", 0.15),       # smallest: volatile sparkle only
    ("patchouli oil", 0.45),         # base ground, does not swamp
    ("cedarwood oil", 0.50),         # dry woody base, firmer ground
]
ETHANOL_G = 21.25
BATCH_G = 25.00
CONCENTRATE_PCT = 15

_amounts = dict(INGREDIENTS)
_ingredient_line = "; ".join(f"{name} {grams:.2f}g" for name, grams in INGREDIENTS)

RECIPE = (
    "BLACK AFTERGLOW (inspired-by)\n"
    "Midnight espresso over vanilla bean: bitter first, sweet in shadow, "
    "never cafe/cupcake.\n"
    f"25g, {CONCENTRATE_PCT}% concentrate: {_ingredient_line}; "
    f"perfumer's ethanol {ETHANOL_G:.2f}g.\n"
    "Coffee leads both: dense CO2, unsweetened-dark; vanilla merely "
    "rounds edges.\n"
    "Pepper+pear sparkle; jasmine/orange blossom lift its heart; "
    "vanilla/patchouli/cedar dry down warm over bitterness.\n"
    "Mix: warm vanilla+patchouli+cedar (dissolve slowest), add coffee, "
    "florals+pear, pepper last (most volatile). Half ethanol, swirl "
    "clear, rest in; never shake air in.\n"
    "Macerate sealed/dark 14 days, swirl daily wk 1. Chill 2h, "
    "filter/decant; cure 7 more days (21 total).\n"
    "Patch-test 1 drop inner elbow, 24h; stop if red/itchy. Supplier's "
    "IFRA Cat 4 limit must beat final % (coffee 3.2, vanilla 2.8, rest "
    "2.0 max). Flammable; avoid eyes/broken skin/flame."
)


def check_gates(recipe):
    """Hard gates from the brief; any failure stops the program."""
    text = recipe.lower()
    assert 950 <= len(recipe) <= 1000, f"length {len(recipe)} outside 950-1000"
    for note in ("coffee", "vanilla", "jasmine", "orange blossom", "pear",
                 "pink pepper", "patchouli", "cedar"):
        assert note in text, f"missing note: {note}"
    concentrate = sum(grams for _, grams in INGREDIENTS)
    assert abs(concentrate + ETHANOL_G - BATCH_G) < 1e-9, "grams do not sum"
    assert abs(concentrate / BATCH_G * 100 - CONCENTRATE_PCT) < 1e-9
    assert _amounts["black coffee CO2"] > _amounts["vanilla absolute"]
    for word in ("macerat", "cure", "patch-test", "ethanol"):
        assert word in text, f"missing: {word}"


def rubric_score(recipe):
    """Self-test against the judge's criteria; 100 only if all pass.

    Internal estimate only: it checks presence and proportion logic,
    not how a pairwise judge will rank this against other entries.
    """
    text = recipe.lower()
    coffee = _amounts["black coffee CO2"]
    vanilla = _amounts["vanilla absolute"]
    others = [g for name, g in INGREDIENTS
              if name not in ("black coffee CO2", "vanilla absolute")]
    checks = [
        (20, "brief: 8 notes + grams + ethanol + batch %",
         all(n in text for n in ("coffee", "vanilla", "jasmine",
                                 "orange blossom", "pear", "pink pepper",
                                 "patchouli", "cedar"))
         and "ethanol 21.25g" in text and "15% concentrate" in text),
        (20, "bitter coffee vs vanilla carries the blend",
         coffee > vanilla and "bitter first" in text
         and "never cafe/cupcake" in text
         and "rounds edges" in text),
        (15, "plausible proportions",
         coffee > vanilla > max(others)
         and _amounts["pink pepper oil"] == min(g for _, g in INGREDIENTS)
         and _amounts["patchouli oil"] <= 0.50
         and _amounts["cedarwood oil"] <= 0.50),
        (15, "simple steps, order with reasons",
         "dissolve slowest" in text and "most volatile" in text
         and "never shake" in text),
        (10, "maceration + curing + filter/decant",
         "macerate" in text and "14 days" in text and "cure 7" in text
         and "filter" in text and "decant" in text),
        (10, "patch test + concrete safety limits",
         "patch-test 1 drop" in text and "24h" in text
         and "ifra cat 4" in text and "3.2" in text and "2.8" in text
         and "flammable" in text),
        (10, "sensory opening + evolution, <=1000 chars, no filler",
         "midnight espresso" in text and "sparkle" in text
         and "dry down" in text and len(recipe) <= 1000),
    ]
    score = sum(points for points, _, ok in checks if ok)
    for points, label, ok in checks:
        print(f"  {'PASS' if ok else 'FAIL'} {points:>2}  {label}")
    print(f"Rubric self-test (internal estimate): {score}/100")
    assert score == 100, "rubric below 100; fix before submitting"
    return score


def main():
    check_gates(RECIPE)
    rubric_score(RECIPE)
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(RECIPE)
    except OSError:
        out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                "entry.txt")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(RECIPE)
    print(f"Wrote {out_path}: {len(RECIPE)} characters")
    print("---")
    print(RECIPE)


if __name__ == "__main__":
    main()
