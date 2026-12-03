"""Entry for make.fun bounty u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e.

Writes one complete fried rice recipe to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Python standard library only, deterministic.
"""

import os
from pathlib import Path

RECIPE = (
    "Duck-Fat Black-Garlic Fried Rice (serves 2, 25 min)\n"
    "Rice: 400g cooked, day-old/tray-dried 30 min.\n"
    "Sauce: 1 tbsp soy, 1 tsp black vinegar, 1 tsp honey, 1/2 tsp white pepper.\n"
    "Protein: duck breast 180g skin-on, scored, 1cm dice.\n"
    "Vegetables: 100g cabbage 2cm, 60g pickled mustard greens, rinsed.\n"
    "Egg: 2 beaten + 1 yolk, pinch salt.\n"
    "Aromatics: 4 black garlic (sweet, soft), mashed; 2 garlic sliced; 3 spring onions; 1 lime.\n"
    "Steps: 1) Cold pan skin-down, med 6 min: skin crisp, fat renders; meat 1 min; chop skin/meat. "
    "2) High, 1 tbsp fat: cabbage press 60 sec, charred; out. "
    "3) Med: eggs 30 sec ribbons; out. "
    "4) High, 1 tbsp fat: garlics 30 sec; rice press 2 min; toss 90 sec. "
    "5) Sauce round edge 20 sec caramel; toss 30 sec veg/meat/egg; skin/onion/lime top.\n"
    "Variations: A) chicken thigh 180g skin-on, same. B) mushrooms 200g browned 5 min + tofu 100g.\n"
    "Tips: 1) Separate: dry rice, thin layer; wet steams. "
    "2) Smoky: duck fat, charred cabbage, caramel edge. "
    "3) Never soggy: pickle drained, sauce tiny."
)


def validate(recipe: str) -> None:
    """Assert the sealed gate and the brief's required sections, locally."""
    encoded = recipe.encode("utf-8")
    assert 1 <= len(recipe) <= 1000, f"gate: {len(recipe)} chars, want 1-1000"
    assert recipe.strip(), "gate: text is only white space"
    assert encoded.decode("utf-8") == recipe, "gate: not clean UTF-8"
    for marker in ("TODO", "TBD", "placeholder", "lorem"):
        assert marker.lower() not in recipe.lower(), f"placeholder text: {marker}"
    required = [
        "serves 2, 25 min", "400g cooked", "day-old/tray-dried 30 min",
        "Sauce:", "1 tbsp soy", "1 tsp black vinegar", "1 tsp honey",
        "1/2 tsp white pepper",
        "Protein:", "duck breast 180g", "skin-on",
        "Vegetables:", "100g cabbage", "60g pickled mustard greens",
        "Egg:", "2 beaten",
        "Aromatics:", "4 black garlic", "2 garlic sliced", "3 spring onions",
        "Steps:", "med 6 min", "High", "60 sec", "30 sec", "2 min", "90 sec",
        "20 sec caramel",
        "Variations:", "A)", "B)", "Tips:", "1) Separate:", "2) Smoky:",
        "3) Never soggy:",
    ]
    for needle in required:
        assert needle in recipe, f"missing required section: {needle!r}"


def _self_test() -> None:
    """Negative tests: the validator must reject broken recipes."""
    validate(RECIPE)
    for broken in ("", "x" * 1001, RECIPE.replace("Tips:", "Notes:")):
        try:
            validate(broken)
        except AssertionError:
            continue
        raise AssertionError("validator accepted a broken recipe")


def main() -> None:
    _self_test()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
