# Reproducing PC-MPRS-01-050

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

- [code/precision/check.py](code/precision/check.py)

The calculation list is in [COMMANDS.json](COMMANDS.json). The runner stops at the first nonzero exit code. Some exhaustive checks may take several minutes.

### Additional results

From the extracted directory use Python 3.11 or later with assertions enabled. The program requires only the standard library.

~~~sh
python -B rechecks/weights.py
~~~

Compare [the expected output](rechecks/weights.txt). The program tests the sieve quadratic form, finite exponents, assignments of prime factors, fibers through 30000 and the weighted divisor classification through 300000. The last check uses two enumerations of the Carmichael numbers and includes ties. These checks concern the finite identities. The error estimates and limiting constants require the arguments in the paper.
