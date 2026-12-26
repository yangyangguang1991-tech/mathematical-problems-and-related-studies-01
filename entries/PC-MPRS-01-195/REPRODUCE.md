# Reproducing PC-MPRS-01-195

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

Run the following command in the entry directory with Python 3.11 or newer and assertions enabled.

~~~sh
python -B rechecks/magnetic_check.py
~~~

Compare [the recorded output](rechecks/magnetic_check.txt). The standard-library code encloses pi by the Machin identity and alternating sums. Taylor bounds and directed integer rounding enclose the first 12000 levels, with the tail bounded separately. Eight intervals are compared against the eta expansion and each confines the answer to a single nearest integer. The same file checks 601 signs, 599 adjacent inequalities and 120 determinants of orders 1 through 10 by fraction-free elimination.
