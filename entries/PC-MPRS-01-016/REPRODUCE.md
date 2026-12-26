# Reproducing PC-MPRS-01-016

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

Use Python 3.11 or later with assertions enabled. Run from the entry directory.

~~~sh
python -B rechecks/progressions.py
~~~

Compare [the expected output](rechecks/progressions.txt). The three calculations concern divisor layers for squarefree products through 699, unit products modulo each integer through 50 with two to six free positions, and the nineteen candidate prime pairs for the even branch. The middle calculation checks every residue of a possible prefix against direct enumeration of its last two factors after the forced-divisor and product checks. These finite calculations do not verify asymptotic estimates.
