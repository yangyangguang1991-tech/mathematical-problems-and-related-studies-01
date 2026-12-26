# Reproducing PC-MPRS-01-046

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

### Primary calculations

Run the supplied calculations on a temporary copy. The runner preserves the distributed files. The scripts include assertions and illustrative computations, whose coverage differs.

~~~sh
python -B run.py
~~~

- [code/strong/check-classes.py](code/strong/check-classes.py)
- [code/strong/enumerate3.py](code/strong/enumerate3.py)
- [code/strong/independent.py](code/strong/independent.py)

The calculation list is in [COMMANDS.json](COMMANDS.json). The runner stops at the first nonzero exit code. Some exhaustive checks may take several minutes.

### Additional results

Use Python 3.11 or later, with assertions enabled, from the entry directory.

~~~sh
python -B rechecks/exponent_classes.py
~~~

Compare [the expected output](rechecks/exponent_classes.txt). The first check compares the period formula against all exponents for odd moduli from 3 through 599. It forms the scalar polynomials from binomial coefficients and compares them with arithmetic in the quadratic ring. The second checks the example with period 390. The last checks the sign implications, the four defining residues and the highest extra power of three for every odd number from 3 below 50000 and four listed examples. These computations give no asymptotic estimate.
