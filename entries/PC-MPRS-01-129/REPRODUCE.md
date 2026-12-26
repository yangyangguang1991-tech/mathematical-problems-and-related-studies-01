# Reproducing PC-MPRS-01-129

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

Use Python 3.11 or later with assertions enabled.

~~~sh
python -B rechecks/two_blocks.py
~~~

The [recorded results](rechecks/two_blocks.txt) compare the minimum order with the inequalities in 18,471 cases. For 196 cases the entire interpolation calculation takes place in a rational quotient algebra. The script also checks the two earlier families through order 30 and the totient estimate through 999. The algorithm on irreducible components is proved mathematically. The script does not implement a Skolem decision procedure.
