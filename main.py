"""Write the competition entry: one Indonesian recipe, to /output/entry.txt.

The entry is a single concrete recipe for Soto Ayam Lamongan (East Java),
written from scratch for a home cook: dish, ingredients with amounts, and
ordered steps. This program only writes that text out, deterministically.
"""

import argparse
import os

ENTRY = """SOTO AYAM LAMONGAN (East Java, serves 4)
Golden turmeric broth, shredded chicken, glass noodles, koya melting in. Fragrant, warming.

INGREDIENTS
1 chicken (1.2 kg), jointed, 2 L water
4 shallots, 3 garlic cloves, 2 cm turmeric, 2 cm ginger, 3 candlenuts
3 stalks lemongrass; 4 kaffir lime leaves; 2 bay leaves
1 tbsp coriander; 1 tsp pepper; salt, sugar
100 g glass noodles, soaked; 2 boiled eggs
Bean sprouts, celery, fried shallots, lime, sambal
Koya: 100 g fried shrimp crackers + 2 cloves fried garlic, pounded

METHOD
1. Simmer chicken 30 min until it shreds easily; lift out, fry till golden, shred, keep stock.
2. Grind shallots, garlic, turmeric, ginger, candlenuts, coriander to a paste; fry in 3 tbsp oil, medium heat 3 min until fragrant.
3. Stir paste into stock with lemongrass, lime leaves, bay, pepper; simmer 15 min. Season.
4. Divide noodles, sprouts, chicken in bowls; ladle over hot broth.
5. Top with egg, celery, fried shallots, koya. Squeeze lime, add sambal, eat at once.
"""


def main() -> None:
    parser = argparse.ArgumentParser(description="Write the recipe entry.")
    parser.add_argument("--output", default=None,
                        help="Output directory (or entry.txt file path).")
    args = parser.parse_args()

    out_dir = args.output or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if out_dir.endswith(".txt"):
        path = out_dir
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    else:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")

    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
