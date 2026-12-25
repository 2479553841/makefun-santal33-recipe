# DONE - makefun-santal33-recipe

## What was made

A self-contained Python 3.13 entry (`main.py`, standard library only, imports
`os`) that writes the recipe below to `/output/entry.txt`, or to
`$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable is set. It creates the
output directory if needed and never calls `os.chmod`.

## How to try it

```sh
MAKEFUN_OUTPUT_DIR=./out python3 -P -s main.py
cat out/entry.txt
```

## Recipe as shipped

```text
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
```

## Numbers

- Top 0.80 g, heart 5.20 g, base 4.00 g; concentrate total **10.00 g**.
- Alcohol **40.00 g**; finished mass **50.00 g** at **20% w/w**.
- Text length **961 characters / 961 UTF-8 bytes** (ASCII only), under the
  1-1000 gate.

## Why the proportions fit the criteria

- **Subject:** names every published Santal 33 facet - sandalwood, violet,
  cardamom, iris, ambrox, cedar, leather - with top, heart, base, dilution,
  mix, macerate and patch test all present.
- **Realism:** real perfumery materials, all weighable on a 0.01 g scale (IBQ on
  0.001 g); grams sum exactly to 10.00 g and dilute to 50.00 g.
- **Balance:** sandalwood leads at 35% but cedar (15%), ambroxan (13%) and
  guaiacwood (11%) share the wood; labdanum/IBQ/musk/benzoin (16%) give the
  creamy, smoky, leathery base; no material is a majority.
- **Clarity:** sections, one material per line, grams, a total, a dilution line,
  then ordered mix/macerate steps.
- **Safety:** patch test on the finished dilution for 24-48 h with stop signs,
  broken-skin/eyes/children cautions, flammability, and the 0.02 g IBQ limit.

## Files

`main.py`, `README.md`, `LICENSE` (MIT), `DONE.md`.

## Checked

Ran two runs with `MAKEFUN_OUTPUT_DIR` at separate temp dirs using the grader's
exact flags, `python3 -P -s main.py` (including a missing nested directory);
outputs were byte-identical, 961 chars / 961 bytes, ASCII, first line and all
required labels present, material weights sum to 10.00, and the written text
matches SPEC.md section 5.1 exactly. A 39-check local verifier also confirmed
the subtotals, the 40.00 g alcohol and 20% w/w dilution, that `main.py` imports
only `os` and contains no `chmod`, network, `subprocess`, `eval` or `exec`, that
`entry/` holds only the four required files, and that the README badges and MIT
LICENSE are correct. The default `/output` path was not exercised locally
because `/output` does not exist on this machine; the code uses it when
`MAKEFUN_OUTPUT_DIR` is unset.

## Left

Nothing in the build. Submission, repo creation, GitHub About and transcript
bundling are Muse's next-morning steps; see the task-root `NOTES.md`.
