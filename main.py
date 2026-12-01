"""Donut Duel entry: one complete high-protein donut recipe for 1 kg flour.

Writes the winning recipe text to entry.txt in MAKEFUN_OUTPUT_DIR
(default /output). Stdlib only.
"""

import os

RECIPE = """OVERNIGHT DONUTS — 1 kg flour, about 24.
Mix 1,000 g high-protein flour, 7 g instant yeast, 90 g sugar and 15 g salt. Warm 450 ml milk to 35°C, whisk in 2 eggs, mix into a dough. Knead 10–12 minutes until smooth, knead in 80 g butter until glossy. Rest 20 minutes.
Cover and chill in the fridge 8–12 hours overnight — the slow cold proof builds flavour and relaxes the gluten. Next morning, warm 30 minutes, roll to 1.5 cm, cut 8 cm rings, proof 30–40 minutes until puffy.
Fry at 175–180°C, 90 seconds per side, until deep golden. Drain on a wire rack.
Topping 1 — Vanilla glaze: 200 g icing sugar, 3 tbsp milk, 1 tsp vanilla; dip warm donuts.
Topping 2 — Cinnamon sugar: toss hot donuts in 100 g sugar with 2 tsp cinnamon.
Tips: 1) Only 7 g yeast — a long cold proof needs less yeast, or it over-rises in the fridge. 2) Keep oil at 175–180°C — cold dough hits hot oil best. 3) Proof only until a poke springs back slowly; over-proofed rings fry flat and greasy."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
