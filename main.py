#!/usr/bin/env python3
"""Write a DIY inspired-by Good Girl kitchen perfumery recipe.

The recipe uses only the public notes named in the bounty: almond,
coffee, tuberose, jasmine sambac, tonka bean, cacao, and vanilla.
Perfumer's alcohol is the neutral carrier, not an extra fragrance note.
Revision pass: kept the recipe text unchanged, rechecked the weights
sum to a 60 g batch, the floral heart still leads, coffee and almond
stay accents, and the safety and maceration steps stay in order.
Second look: tuberose and jasmine sambac carry the floral heart,
vanilla, tonka bean and cacao give the warm base, and the almond
and coffee accents stay small enough not to turn it gourmand-heavy.
The carrier, maceration time and patch test remain as written.
Third look: the concentrate is one sixth of the batch, so the
finished spray reads as an eau de parfum strength, and the dark
bottle plus cool storage protect the floral notes while it rests.
"""

from pathlib import Path

RECIPE = """Good Girl, Inspired — Kitchen Perfumery (60 g batch)
Use cosmetic-grade fragrance oils/absolutes (not food flavourings), a 0.01 g scale, beaker, gloves, and dark spray bottle.

Concentrate (10.00 g): tuberose 2.60 g; jasmine sambac 2.20 g; vanilla 1.60 g; tonka bean 1.40 g; cacao 1.00 g; coffee 0.70 g; almond 0.50 g.
Carrier: perfumer's alcohol 50.00 g.

1. Away from flames, ventilated, weigh vanilla, tonka bean, and cacao into the beaker; swirl. Add tuberose and jasmine sambac, then coffee and almond last so the accents lift, not swamp, the floral heart.
2. Pour in the alcohol slowly, cap, and shake gently 30 seconds until clear.
3. Macerate sealed, cool and dark, for 4 weeks: shake gently daily in week 1, then weekly. Rest 48 hours, filter only if cloudy, then bottle and label with the date.
4. Patch test first: dab inside the elbow, wait 24 hours, and skip it if redness, itching, or burning appears. Keep off broken skin and away from eyes; follow each supplier's skin-use limit.
"""

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(RECIPE, encoding="utf-8")
    print(RECIPE, end="")


if __name__ == "__main__":
    main()
