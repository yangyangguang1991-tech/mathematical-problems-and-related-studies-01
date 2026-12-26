# Reproducing PC-MPRS-01-125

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
python -B rechecks/reflection.py
~~~

The program checks the exact Laurent product and its reversal, tests both differentiated identities by rational arithmetic, checks the moments of the example row and recalculates the unit equation exponent. It does not certify the geometric classification or the analytic inputs. Compare the [recorded output](rechecks/reflection.txt).
