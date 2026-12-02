"""Entry for make.fun bounty u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e.

Writes one complete fried rice recipe to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Python standard library only, deterministic.
"""

import os
from pathlib import Path

RECIPE = (
    "Smoky Chorizo-Charred Tomato Fried Rice (serves 2, 25 min)\n"
    "Rice: 400g cooked, day-old/tray-dried 30 min.\n"
    "Sauce: 200g cherry tomatoes halved, 1 tsp smoked paprika, 1 tbsp sherry vinegar, 1/2 tsp salt.\n"
    "Protein: 90g chorizo (paprika sausage), 1cm dice.\n"
    "Vegetables: 80g peas.\n"
    "Egg: 2 beaten, pinch salt.\n"
    "Aromatics: 3 garlic cloves, 1 shallot diced, 1/2 lemon zested, 1 tbsp oil.\n"
    "Steps: 1) Med-high: chorizo+oil 3 min, crisp, red fat renders; out, save fat. "
    "2) High: tomatoes cut-down 4 min charred; mash paprika/salt in, 2 min thick jam; garlic+shallot 1 min. "
    "3) Medium: jam aside, eggs 40 sec ribbons; out. "
    "4) High: rice, press 2 min, toasted; toss 2 min jam/peas/chorizo. "
    "5) Off heat: egg/vinegar/zest in; serve.\n"
    "Variations (no chorizo): A) prawns 150g 1 min/side + saffron pinch in jam. "
    "B) mushrooms 200g browned 5 min + chickpeas 100g.\n"
    "Tips: 1) Separate: dry rice; wet steams/clumps. "
    "2) Smoky: thin layer, no crowding: contact toasts. "
    "3) Never soggy: jam not liquid; acid off heat; serve uncovered."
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
        # servings + total time, and the rice base with its drying prep
        "serves 2, 25 min", "400g cooked", "day-old/tray-dried 30 min",
        # exact amounts: sauce, protein, vegetables, egg, aromatics
        "Sauce:", "200g cherry tomatoes", "1 tsp smoked paprika",
        "1 tbsp sherry vinegar", "1/2 tsp salt",
        "Protein:", "90g chorizo", "1cm dice",
        "Vegetables:", "80g peas",
        "Egg:", "2 beaten",
        "Aromatics:", "3 garlic cloves", "1 shallot diced", "1/2 lemon zested",
        # timed steps with heat levels
        "Steps:", "Med-high:", "High:", "Medium:", "Off heat:",
        "3 min", "4 min", "2 min", "40 sec", "1 min",
        # two variations, three separate/smoky/never-soggy tips
        "Variations", "A)", "B)", "Tips:", "1) Separate:", "2) Smoky:", "3) Never soggy:",
    ]
    for needle in required:
        assert needle in recipe, f"missing required section: {needle!r}"


def main() -> None:
    validate(RECIPE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
