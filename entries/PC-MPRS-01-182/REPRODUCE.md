# Reproducing PC-MPRS-01-182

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

- [code/mixed_radix_joint/check_constants.py](code/mixed_radix_joint/check_constants.py)
- [code/mixed_radix_joint/check_layers.py](code/mixed_radix_joint/check_layers.py)
- [code/mixed_radix_joint/check_roots.py](code/mixed_radix_joint/check_roots.py)

The calculation list is in [COMMANDS.json](COMMANDS.json). The runner stops at the first nonzero exit code. Some exhaustive checks may take several minutes.

### Additional results

From the extracted entry directory use Python 3.11 or later with assertions enabled. The tests use the standard library.

~~~sh
python -B rechecks/six182.py
~~~

Compare [six182.txt](rechecks/six182.txt). The six coefficient recursions are checked through degree ten thousand. The root test checks that the required pair of paperfolding poles and the selected Cantor zero avoid earlier supports. For odd integers M in the program the periodic matrix has period 4M, with two inputs for each divisor of M. Rational elimination gives its quotient rank. The separate mixed-radix scripts check the two matrices in Theorem 1.
