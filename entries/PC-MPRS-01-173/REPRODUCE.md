# Reproducing PC-MPRS-01-173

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

From the entry directory, use Python 3.11 or later with assertions enabled.

~~~sh
python -B rechecks/arrivals.py
~~~

The independent script tests every binary prefix through length 15, every positive composition of totals up to 16 with at most seven parts, and first arrivals for ten targets through 4,096. It checks the twelve paths in Section 7 at every ordinary step. The tables count blocks by width and give the largest cell for the exact pair of clocks. They illustrate the finite definitions. The density, tail and mixing estimates used in the proof have separate sources. Compare the [recorded output](rechecks/arrivals.txt).
