# Pitch the 1 kg High-Protein Pizza

[![make.fun](https://make.fun/badge/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0.svg)](https://make.fun/bounty/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0)
[![rank](https://make.fun/badge/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0/Hasanrdp/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0/rank.svg)](https://make.fun/bounty/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0)
[![reward](https://make.fun/badge/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0/Hasanrdp/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0/reward.svg)](https://make.fun/bounty/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0)

Entry for the [make.fun bounty "Pitch the 1 kg High-Protein Pizza"](https://make.fun/bounty/u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0).

## What it does

`main.py` writes one short pitch for the 1 kg high-protein pizza recipe to
`/output/entry.txt`. The pitch makes the case for the recipe in plain words:
what goes in it, how a whole kilo of pizza still lands a high protein count,
and why it is worth baking.

The pitch is built on a concrete, believable recipe: a dough of 250 g bread
flour kneaded with 200 g fat-free Greek yogurt, 120 g tomato passata,
120 g mozzarella and 30 g parmesan, topped with 100 g chicken breast and
60 g turkey pepperoni, peppers and mushrooms — about 130 g of protein in the
whole kilo. Twelve minutes in a home oven at 250°C, everything from a normal
supermarket.

## Run it

```sh
python3 main.py
```

It prints the output path, character count and SHA-256, and exits non-zero
unless the written file matches the pinned expected text exactly
(595 characters, UTF-8, no trailing newline). The program is deterministic:
every run writes the same bytes.

## Files

- `main.py` — the entry program (the only code the entry runs)
- `LICENSE` — MIT
- `.makefun/owner.json` — the payout wallet for this entry
