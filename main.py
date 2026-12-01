#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza - make.fun entry.

Writes one short pitch for the 1 kg high-protein pizza recipe to
/output/entry.txt. Deterministic: the same text, byte for byte, on every
run. The pitch names the ingredients and amounts that carry a whole kilo
of pizza to about 130 g of protein, sells the eating, and stays practical
for an ordinary cook with a home oven and shop-bought ingredients.
"""

import hashlib
import os
import sys

PITCH = "Your gym bro wants chicken and rice again. Bake this instead: a full kilo of pizza with about 130 g of protein hiding inside it. The dough is 250 g bread flour kneaded with 200 g fat-free Greek yogurt — chewy, golden, blistered at the edges, no protein powder. Then 120 g tomato passata, 120 g mozzarella and 30 g parmesan for the cheese pull, 100 g chicken breast and 60 g turkey pepperoni, peppers and mushrooms. Twelve minutes at 250°C in an ordinary home oven and dinner is a whole pizza that tastes like a cheat meal and counts like a meal plan. One kilo. One tray. Zero willpower required."

# Pinned by the author: the exact expected output, checked before printing.
EXPECTED_CHARS = 595
EXPECTED_SHA256 = "2c35972150e0c8d5eb8a3a46e643a19ab1cc897db168acf305affc9473be00cb"

OUTPUT_PATH = "/output/entry.txt"


def main():
    text = PITCH
    if not 1 <= len(text) <= 600:
        print("pitch out of gate range: %d chars" % len(text), file=sys.stderr)
        return 1
    data = text.encode("utf-8")
    digest = hashlib.sha256(data).hexdigest()
    if len(text) != EXPECTED_CHARS or digest != EXPECTED_SHA256:
        print("pinned output mismatch: chars=%d sha256=%s" % (len(text), digest),
              file=sys.stderr)
        return 1
    out_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if written != data:
        print("read-back mismatch", file=sys.stderr)
        return 1
    print("wrote %s (%d chars, sha256 %s)" % (OUTPUT_PATH, len(text), digest))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
