# Reproducing PC-MPRS-01-130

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
python -B rechecks/expansions.py
~~~

Exact Laurent products test the examples, integer parameter counts test the largest Schanuel tuple length used in the low-order argument, and squarefree moduli test the progression count. These computations do not test transcendence or the general finiteness argument. Compare the [recorded output](rechecks/expansions.txt).
