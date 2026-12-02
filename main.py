#!/usr/bin/env python3
"""Entry for 'The Seriously Upgraded Fried Rice Recipe' (make.fun).

Writes one complete fried rice recipe as UTF-8 text to /output/entry.txt.
Deterministic: the text is a fixed constant, so every run produces
byte-identical output. No network, no randomness, no input files.
"""

import os
import sys

RECIPE = """SMOKY CHILLI-CRISP BUTTER FRIED RICE, from 2 cups day-old rice (300g).

SAUCE: 1 tbsp light soy, 1 tsp dark soy, 1 tbsp kecap manis, 1 tsp fish sauce, 1/2 tsp sugar, pinch white pepper.
PROTEIN: 150g diced chicken thigh. VEG: 80g peas, 1 carrot. EGG: 2 eggs, beaten. AROMATICS: 3 garlic cloves, 1 shallot, spring onions, 1 tbsp chilli crisp.

1. Heat wok on HIGH 2 min; add 1 tbsp oil, fry garlic and shallot 30 sec.
2. Add chicken, sear 3 min.
3. Scramble eggs 45 sec on MED-HIGH.
4. Add rice, press flat, leave 2 min to char. Toss, pour sauce round the edge, add peas and carrot; fry 3 min on HIGH.
5. Off heat, stir in chilli crisp and 1 tbsp brown butter.

VARIATIONS: (1) Prawn — swap chicken for 150g prawns, add lime zest. (2) Veggie — swap chicken for 150g smoked tofu.

TIPS: (1) Cold day-old rice only — fresh rice clumps. (2) Never crowd the wok; char in batches for wok hei. (3) Sauce on the hot edge, never on the rice, so grains stay dry."""


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    return 0


if __name__ == "__main__":
    sys.exit(main())