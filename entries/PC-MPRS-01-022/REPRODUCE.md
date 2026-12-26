# Reproducing PC-MPRS-01-022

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

- [code/spectrum/check.py](code/spectrum/check.py)
- [code/spectrum/gamma.py](code/spectrum/gamma.py)

The calculation list is in [COMMANDS.json](COMMANDS.json). The runner stops at the first nonzero exit code. Some exhaustive checks may take several minutes.

### Additional results

From the extracted directory use Python 3.11 or newer with assertions enabled.

~~~sh
python -B rechecks/progressions.py
~~~

Compare [the reference output](rechecks/progressions.txt). The program checks exact progression indicators, alternating sieve bounds on a finite interval, divisor moments at prime powers, the kernels of repeated differences, products in complementary sizes and the excess formula for cyclic products. These are finite tests of the algebra used in the arguments. The limiting estimates require the proofs.
