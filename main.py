"""Orange-Marmalade Silk: a DIY perfume recipe after Coco Mademoiselle.

Writes the entry text to /output/entry.txt (786 characters, limit 800).
The blend covers all nine public notes in order: Sicilian orange and
bergamot FCF on top, May rose, jasmine and lychee in the heart, and
patchouli, vetiver, vanilla and white musk at the base. Ninety drops
(about 4.5 ml) in 25 ml perfumer's alcohol gives a true 15% eau de
parfum that a beginner can mix in one afternoon and wear the next day.
"""

import os

ENTRY = """Orange-Marmalade Silk, after Coco Mademoiselle (30 ml)
Need: 25 ml perfumer's alcohol, 30 ml spray bottle, skin-safe perfume oils.
1. Base first, into the alcohol: white musk 12 drops, vanilla 10, patchouli 8, vetiver 4.
2. Heart: May rose 14, jasmine 8, lychee 6.
3. Top last: Sicilian orange 18, bergamot FCF 10. (90 drops, ~4.5 ml: a true 15% eau de parfum.)
4. Cap, shake 20 seconds, rest overnight in the dark. Shake, spray.
My twist: extra orange folded into vanilla makes a marmalade accord, so the citrus sparkle survives the dry-down instead of vanishing in ten minutes. First spray: orange peel snapped over lychee and rose; hours later, warm patchouli-musk, like a silk scarf that kept yesterday's hug.
Patch-test first; FCF bergamot avoids sun sensitivity; keep from flames."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 800, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
