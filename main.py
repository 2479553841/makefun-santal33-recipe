"""Write the Santal 33-inspired recipe to /output/entry.txt."""

import os

RECIPE = """
Santal 33-Inspired EDP (20%)
Weigh all on 0.01 g; IBQ on 0.001 g. Makes 50 g.

Top
Cardamom EO 0.70 g
Violet leaf absolute 0.10 g

Heart
Sandalwood oil (Santalum spicatum) 3.50 g
Cedarwood (Virginia) EO 1.50 g
Orris (iris) absolute 0.20 g

Base
Guaiacwood EO 1.10 g
Labdanum absolute 0.68 g
Isobutyl quinoline 0.02 g
Ambroxan 1.30 g
Ethylene brassylate (musk) 0.60 g
Benzoin absolute 0.30 g
Concentrate total 10.00 g

Dilution: add 40.00 g perfumer's alcohol (96% ethanol) for 20% w/w.

Mix: combine top, heart and base in a glass vial; swirl 5 min; add alcohol; cap and swirl again.

Macerate: 4 weeks in a cool, dark place, shaking daily the first week; chill 24 h, filter through a coffee filter, bottle.

Patch test: apply 1 drop of the finished dilution to the inner forearm, cover for 24-48 h; stop if redness, itching or burning. Do not use on broken skin, near eyes or on children. Flammable; keep from flame. IBQ is a potent sensitiser: keep to 0.02 g.
""".strip()


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(RECIPE)


if __name__ == "__main__":
    main()
