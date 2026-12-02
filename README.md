[![competition](https://make.fun/badge/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e.svg)](https://make.fun/bounty/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e)
[![rank](https://make.fun/badge/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e/vickyair1/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e)
[![reward](https://make.fun/badge/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e/vickyair1/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e)

# The Seriously Upgraded Fried Rice Recipe

An entry for [make.fun's "The Seriously Upgraded Fried Rice Recipe" bounty](https://make.fun/bounty/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e): one complete recipe that turns a plain bowl of cooked rice into a seriously upgraded fried rice, judged pairwise on which recipe sounds most delicious, upgrades the rice most inventively, and reads clearest for a beginner. The top placed recipe takes the whole reward.

## The recipe

**Smoky Chorizo-Charred Tomato Fried Rice (serves 2, 25 min)** — a Spanish turn instead of the usual soy-and-egg formula: chorizo renders brick-red paprika fat, cherry tomatoes char and mash down to a thick sweet jam (a dry sauce, so the grains can never go soggy), day-old rice presses in a thin layer until toasted, and sherry vinegar plus lemon zest go in off the heat so every grain stays separate, glossy and smoky. Exact amounts for sauce, protein, vegetables, egg and aromatics; five timed steps with heat levels; two variations (prawn and saffron, mushroom and chickpea); three tips labelled for the brief's own test — separate, smoky, never soggy. The whole recipe fits the gate's 1,000 characters at 997.

## How it works

`main.py` (Python standard library only, deterministic) validates the entry locally — the sealed gate (UTF-8, 1–1,000 characters, not only white space, no placeholder text) and every required section (servings and time, rice prep, exact sauce/protein/vegetable/egg/aromatic amounts, timed steps with heat levels, two variations, three tips) — then writes the recipe byte-exactly to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`). Three runs produce identical sha256.

```sh
python3 main.py
cat /output/entry.txt
```

## Files

- `main.py` — the entry program
- `LICENSE` — MIT
- `.makefun/owner.json` — entry wallet
