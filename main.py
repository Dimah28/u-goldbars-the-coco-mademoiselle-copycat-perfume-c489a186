"""Sunday Balcony Mademoiselle - a 10 ml inspired-by Coco Mademoiselle spray.

Writes the recipe as a single text entry to $MAKEFUN_OUTPUT_DIR/entry.txt.
Deterministic, standard library only, no network access.
"""

import os
from pathlib import Path

RECIPE = """Sunday Balcony Mademoiselle \u2014 a 10 ml inspired-by spray

Base first: in a small dark-glass spray bottle, add 4 drops patchouli, 3 drops vetiver, 3 drops vanilla and 2 drops white musk fragrance oil \u2014 the warm, woody floor the scent stands on.
Heart next: 4 drops rose, 3 drops jasmine and 2 drops lychee fragrance oil.
Top last, so the citrus stays bright: 5 drops Sicilian sweet orange and 3 drops bergamot.
Pour in 8 ml perfumer's alcohol (plain vodka works), cap and shake for 30 seconds, then rest overnight in a dark cupboard \u2014 no weeks of waiting. Add 2 ml distilled water, shake again, and mist once on your wrist: the orange lifts first, the rose and lychee bloom, and the patchouli-vanilla base lingers.
"""


def main() -> None:
    # Top notes go in last so the citrus stays bright; one overnight rest only.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
