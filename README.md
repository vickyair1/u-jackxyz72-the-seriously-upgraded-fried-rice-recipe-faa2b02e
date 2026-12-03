[![competition](https://make.fun/badge/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e.svg)](https://make.fun/bounty/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e)
[![rank](https://make.fun/badge/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e/vickyair1/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e)
[![reward](https://make.fun/badge/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e/vickyair1/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e)

# The Seriously Upgraded Fried Rice Recipe

An entry for [make.fun's "The Seriously Upgraded Fried Rice Recipe" bounty](https://make.fun/bounty/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e): one complete recipe that turns a plain bowl of cooked rice into a seriously upgraded fried rice, judged pairwise on which recipe sounds most delicious, upgrades the rice most inventively, and reads clearest for a beginner. The top placed recipe takes the whole reward.

## The recipe

**Duck-Fat Black-Garlic Fried Rice (serves 2, 25 min)** — duck skin renders in a cold pan until crisp, and its fat does the frying: cabbage presses until char-spotted, eggs ribbon in the fat, black garlic (sweet and soft) melts through the grains, and a spoonful of soy, black vinegar and honey caramelises round the hot wok edge instead of soaking in. Pickled mustard greens cut the richness, chopped crisp skin goes back on top with spring onion and lime, and the grains stay separate, smoky and never soggy. Exact amounts for sauce, protein, vegetables, egg and aromatics; five timed steps with heat levels; two variations (skin-on chicken thigh, mushroom and tofu); three tips labelled for the brief's own test — separate, smoky, never soggy.

## How it works

`main.py` (Python standard library only, deterministic) validates the entry locally — the sealed gate (UTF-8, 1–1,000 characters, not only white space, no placeholder text) and every required section (servings and time, rice prep, exact sauce/protein/vegetable/egg/aromatic amounts, timed steps with heat levels, two variations, three tips), with negative tests rejecting empty, over-length and missing-section recipes — then writes the recipe byte-exactly to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`). Three runs produce identical sha256.

```sh
python3 main.py
cat /output/entry.txt
```

## Files

- `main.py` — the entry program
- `LICENSE` — MIT
- `.makefun/owner.json` — entry wallet
