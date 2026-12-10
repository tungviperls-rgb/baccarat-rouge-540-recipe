#!/usr/bin/env python3
"""Write the Baccarat Rouge 540 home recipe to /output/entry.txt.

An original inspired-by blend built from the fragrance's public notes
(saffron and jasmine on top; amberwood and ambergris in the heart; fir
balsam, cedar, sugar cane, ambroxan and oakmoss in the base). The program
is deterministic: it always writes the same text.
"""

import os

RECIPE = """Baccarat Rouge 540 at home \u2014 inspired-by blend, 5 ml at 20%
You need: saffron absolute, jasmine absolute, amberwood 10%, ambergris tincture, fir balsam, cedarwood, sugar-cane absolute, ambroxan 10%, oakmoss absolute, perfumer's alcohol, a 10 ml spray bottle. Buy at a perfumer supply shop (Perfumer's Apprentice); 1 ml vials do.
Blend in order, drops into the bottle: top \u2014 saffron 2, jasmine 4; heart \u2014 amberwood 4, ambergris 3; base \u2014 fir balsam 2, cedarwood 2, sugar cane 1, ambroxan 1, oakmoss 1. 20 drops, about 1 ml of concentrate.
Dilute: add 4 ml perfumer's alcohol (20% eau de parfum). Cap, shake 30 seconds.
Macerate 28 days in a cool dark cupboard; shake gently daily the first week, then leave it alone. Sharp at first; saffron softens and the amberwood-balsam warmth takes over by week 3.
Wear: 1\u20132 sprays on pulse points; it lasts 8+ hours on skin. Store cool and dark, use within 12 months. Safety: patch-test on your inner arm; use low-atranol oakmoss, keep off broken skin.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
