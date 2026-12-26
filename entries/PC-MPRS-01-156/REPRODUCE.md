# Reproducing PC-MPRS-01-156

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

Run the following with Python 3.11 or later and assertions enabled.

~~~sh
python -B rechecks/coverage.py
~~~

Compare the [recorded output](rechecks/coverage.txt). The first seven rows count 657 normalized tables and give the largest number of exceptional residues at each parameter pair. The program also enumerates all 48 three-letter constants of the expanding example, checks the 124 required differences, reconstructs word pairs for offsets from 1 through 32 and independently follows both integer paths through every prescribed branch. The general interval result uses an irrational rotation and does not use a search limit. The search limit in this program only applies to the illustration.
