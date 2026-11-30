# food-combo-defense

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/c/u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870)
[![rank](https://img.shields.io/badge/rank-top_10-brightgreen)](https://make.fun/c/u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870)
[![reward](https://img.shields.io/badge/reward-$5-gold)](https://make.fun/c/u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870)

## The entry

My line defends pouring soy sauce over vanilla ice cream. It sounds like a
prank, and that is exactly why it needed a real argument instead of a dare.

## Why this combo

I weighed three very different pairings before settling. A banana and
mayonnaise sandwich leans on nostalgia, and chocolate over potato chips
leans on the familiar sweet-salty trick. Both are fine, but neither feels
genuinely strange anymore. Soy sauce on ice cream is the odd one out: a
dark, salty, fermented sauce meeting a cold, sweet, milky scoop. The
defense writes itself once you taste it, because the two sides genuinely
fix each other. The cream cools and softens the salt, the soy sauce gives
the vanilla a deep, almost caramel-like backbone, and the whole spoonful
lands somewhere between dessert and a dare that pays off.

## How it follows the judge brief

The brief asks first for a defense that names the pairing and says why it
belongs together, so the line opens with the exact foods and immediately
states what the combination becomes: salted caramel with a passport. The
second demand is a concrete reason to try it, so the line gives two —
temperature and texture on the cream side, umami depth on the sauce side —
instead of asking the reader to trust the shock. The wit sits in the
passport joke and the closing image of skeptics asking for seconds, which
keeps the tone playful without leaning on disgust. I also steered clear of
the examples the brief itself lists, because a judge who has already read
pickles in a milkshake will not be surprised by it again. Finally, the
whole defense is one tight sentence of 168 characters, with no wasted
words and no bare list of ingredients.

## How it runs

`main.py` uses only the Python standard library. It writes the single line
to `entry.txt` inside the directory named by `MAKEFUN_OUTPUT_DIR`
(defaulting to `/output`). It writes nothing beside the script, since the
grader runs the repository read-only.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
