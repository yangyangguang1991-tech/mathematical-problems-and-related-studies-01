# Reproducing PC-MPRS-01-040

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
- [code/lifts/check.py](code/lifts/check.py)

The calculation list is in [COMMANDS.json](COMMANDS.json). The runner stops at the first nonzero exit code. Some exhaustive checks may take several minutes.

### Additional results

Run with Python 3.11 or later from this entry, leaving assertions enabled.

~~~sh
python -B rechecks/power_signs.py
~~~

Compare [the expected output](rechecks/power_signs.txt). The program tests the rational membership criterion for thirteen lists of signed bases and each of the first five positive valuations. The prime search excludes primes at most five. It compares direct powers with the local criterion on small squarefree Carmichael products and enumerates supports for the positive sign at base 15. These tests do not estimate a prime density.
