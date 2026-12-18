"""Kitchen Perfumery entry: writes one beginner DIY perfume recipe
(inspired by the public Black Opium notes) to /output/entry.txt."""

import os

RECIPE = """Inspired-by Black Opium, beginner 30g spray (15% perfume oil). Weigh on a 0.1g scale into a glass bottle:
Top: pear accord 0.30g; pink pepper CO2 (10% in ethanol) 0.20g.
Heart: jasmine sambac absolute 0.60g; orange blossom absolute 0.40g; black coffee CO2 extract 0.80g.
Base: vanilla absolute 1.10g; patchouli essential oil 0.30g; Atlas cedarwood oil 0.80g.
Concentrate = 4.50g. Add perfumer's alcohol (96% ethanol) 25.50g; total 30.00g.
Mix: alcohol last, cap, shake 30 seconds until clear. If cloudy, warm bottle in lukewarm water 5 min, shake again.
Macerate: label with date; store dark and cool 3 weeks, shake daily the first week. Rest 3 days, pour through a paper coffee filter into a spray bottle. Cure 1 more week before wearing.
Safety: flammable - keep from flame/heat. Patch test first: one spray on inner elbow, wait 24-48h; stop if red or itchy. Never on broken skin, face or eyes. Stay under each supplier's IFRA skin limit."""


# Concentrate grams in recipe order (top, heart, base); alcohol makes 30.00g.
CONCENTRATE_G = [0.30, 0.20, 0.60, 0.40, 0.80, 1.10, 0.30, 0.80]
ALCOHOL_G = 25.50


def main() -> None:
    assert round(sum(CONCENTRATE_G), 2) == 4.50
    assert round(sum(CONCENTRATE_G) + ALCOHOL_G, 2) == 30.00
    assert 1 <= len(RECIPE) <= 1000, len(RECIPE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
