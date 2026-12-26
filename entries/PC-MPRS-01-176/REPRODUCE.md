# Reproducing PC-MPRS-01-176

[Entry](README.md) · [Sources](REFERENCES.md)

## Requirements

Use a fresh copy of this entry, with Python 3.11 or newer and assertions enabled. Start each group of commands in the entry directory unless a different location is specified. Use the published package versions where specified.

## Typesetting

Run the following commands with pdfLaTeX from a full TeX Live installation. Start in the entry directory.

~~~sh
cd papers
pdflatex -no-shell-escape -halt-on-error manuscript.tex
pdflatex -no-shell-escape -halt-on-error manuscript.tex
~~~

After the second pass, check that all cross-references resolve and that the fonts contain every symbol.

## Calculations

### Supplementary programs

See [the list of files and commands](SUPPORT.md) for a separate record of these calculations.

From the entry directory, use the following commands. The second includes all optional commands in [SUPPORT.json](SUPPORT.json). Each command runs in a temporary directory with a fresh copy of its own input files.

~~~sh
python -B run_support.py
python -B run_support.py --all
~~~

### Additional results

Run the following commands from the entry folder with Python 3.11 or later, using only the standard library. Keep assertions enabled.

~~~sh
python -B rechecks/onyx_depth.py
python -B rechecks/projections.py
python -B support/set-01/law.py --long
~~~

The [depth log](rechecks/onyx_depth.txt) gives the nine rows of the rounding certificate and tests the first 100,000 onyxes. Its breadth-first search computes distances to the first 1,000 beads without imposing an upper bound on the vertices visited. The [projection log](rechecks/projections.txt) tests down-step inequalities, the forced two-round prefixes and selected finite residue estimates. The decimal enclosure uses rational series bounds. These checks do not verify the ineffective Diophantine assertion by enumeration.

The final command regenerates the four height samples, including integer totals and sums of squares. For each bit length k, divide the mean by k and divide the population standard deviation by the square root of k. All sampled input strings are generated locally.
