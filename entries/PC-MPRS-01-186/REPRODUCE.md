# Reproducing PC-MPRS-01-186

[Entry](README.md) · [Sources](REFERENCES.md)

## Requirements

Use a fresh copy of this entry, with Python 3.11 or newer and assertions enabled. Start each group of commands in the entry directory unless a different location is specified. Use the published package versions where specified.

## Typesetting

Run the following commands with pdfLaTeX from a full TeX Live installation. Start in the entry directory.

~~~sh
cd papers
pdflatex -no-shell-escape -halt-on-error manuscript.tex
pdflatex -no-shell-escape -halt-on-error manuscript.tex
pdflatex -no-shell-escape -halt-on-error support-01.tex
pdflatex -no-shell-escape -halt-on-error support-01.tex
~~~

After the second pass, check that all cross-references resolve and that the fonts contain every symbol.

## Calculations

### Additional results

Use Python 3.11 or later with assertions enabled.

~~~sh
python -B rechecks/binary.py
~~~

Compare [the output](rechecks/binary.txt). The calculation checks the Fibonacci period conditions by modular addition and the factorial coding by direct factorials. It generates all six states of the determinant recursion and compares states 0 through 100 with direct binary elimination. The argument for larger indices uses the determinant expansion. The construction of rational functions uses dimension inequalities and does not require computing their coefficients.

~~~sh
python -B rechecks/mixed_bases.py
~~~

The [additional output](rechecks/mixed_bases.txt) checks the quartic calculation in the finite field, the examples of base classes, 390625 coefficients of the phase product and the binary identity for the third coordinate. The proof of independence is separate from the finite checks.
