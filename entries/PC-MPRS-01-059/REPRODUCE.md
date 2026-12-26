# Reproducing PC-MPRS-01-059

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

- [code/discrepancies.py](code/discrepancies.py)
- [code/verify_chu_irrationality_repair.py](code/verify_chu_irrationality_repair.py)

The calculation list is in [COMMANDS.json](COMMANDS.json). The runner stops at the first nonzero exit code. Some exhaustive checks may take several minutes.

### Additional results

Run the following from this entry directory with Python 3.11 or later. Only the standard library is required.

~~~sh
python -B rechecks/independent.py
~~~

Compare standard output with [the recorded result](rechecks/independent.txt).

The exponent in the dilated sequence is a multiple of both local unit-group exponents. The stripped base is the original index with its factors of ten removed. The two resulting local residues are zero or one. At a fixed lag, only the zero class and its translate are undetermined when the index is known modulo 100000. Bounding both contributions gives an interval of width 2/100000. Sixteen such brackets contain the claimed rational densities.
