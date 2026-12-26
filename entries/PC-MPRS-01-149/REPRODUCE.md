# Reproducing PC-MPRS-01-149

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

### Additional results

Run these commands from the entry folder in the stated order with Python 3.11 or later. Leave assertions enabled.

~~~sh
python -B rechecks/excess.py
python -B rechecks/layers.py
~~~

The first program verifies exact products and order certificates in [the input data](rechecks/indices.json), generates the complete multiplier ranges and computes the reverse graphs. Compare the [per-multiplier output](rechecks/excess.txt). The second program checks the listed rows with a different traversal, using the same input data. It reads the recorded first output and replays the contributing representatives. The columns of its [output](rechecks/layers.txt) give the excess, number of positive terminal orientations, number of path prefixes, number of direct replays and comparison result. Both programs use only the standard library. Allow several minutes.
