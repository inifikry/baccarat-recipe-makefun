#!/usr/bin/env python3
"""DIY Baccarat Rouge 540 home recipe.

Writes one short inspired-by recipe to /output/entry.txt.
Python standard library only; output is fully deterministic.
"""

import os

RECIPE = """DIY Baccarat Rouge 540 (inspired-by, 10 ml eau de parfum)

CONCENTRATE - mix in a 10 ml amber glass bottle, in this order:
- Saffron tincture 10%: 6 drops (steep 3 threads in 2 ml perfumer's alcohol 1 week, strain)
- Jasmine absolute: 2 drops
- Amberwood (cedramber): 4 drops
- Ambroxan 10% in DPG (ambergris note): 4 drops
- Fir balsam absolute: 2 drops
- Cedarwood Virginia: 3 drops
- Ethyl maltol 10% (sugar-cane sweetness): 3 drops
- Oakmoss absolute, IFRA low-atranol: 1 drop

DILUTE: top up with perfumer's alcohol to 10 ml (about 15% parfum). Cap, shake, label the date.

MACERATE: 4 weeks in a cool dark cupboard; shake gently once a week. It smells sharp at first, then rounds into warm amber-saffron.

WEAR & STORE: 1-2 sprays on pulse points; patch-test first, keep off broken skin. Store upright, away from heat and light; use within 12 months. Materials: Perfumer's Apprentice, Eden Botanicals or Creating Perfume.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
