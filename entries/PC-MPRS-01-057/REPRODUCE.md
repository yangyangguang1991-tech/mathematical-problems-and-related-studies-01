# Reproducing PC-MPRS-01-057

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

Run with Python 3.11 or later and assertions enabled.

~~~sh
python -B rechecks/manual.py
python -B rechecks/prefix.py
python -B rechecks/packing.py
~~~

Compare the [twelve exact intervals and additional gain](rechecks/manual.txt), the [prefix count and rational bound](rechecks/prefix.txt) and the [two chain sweeps](rechecks/packing.txt). The last integer beside each bound is the floor of its reciprocal times one hundred million. The first script checks the extra triple throughout all nine subintervals where its status could change. The second regenerates the lines, then independently reads off the integer terms used in each prefix. The third rebuilds the full list of intervals. No optimizer or random seed is required. These are upper bounds on the covering density, with no assertion of local optimality.
