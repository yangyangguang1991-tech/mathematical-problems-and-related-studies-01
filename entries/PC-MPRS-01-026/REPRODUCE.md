# Reproducing PC-MPRS-01-026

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

- [code/transition/local_count.py](code/transition/local_count.py)

The calculation list is in [COMMANDS.json](COMMANDS.json). The runner stops at the first nonzero exit code. Some exhaustive checks may take several minutes.

### Additional results

Run these commands from the entry directory using Python 3.11 or later with assertions enabled.

~~~sh
python -B code/transition/local_count.py
python -B rechecks/count_orbits.py
python -B rechecks/lift_counts.py
~~~

The first two computations read the [modulus and witness](code/transition/witness.json) and compare their results with the [local counts](code/transition/local-counts.csv). Allow time for several million candidate values. The second computes all local counts before reading the comparison table, uses explicit quadratic extension elements at the large primes where the predecessor divides the modulus minus one, and checks the exchange of translated roots in the original polynomial basis. Compare [the output including sign orbits](rechecks/count_orbits.txt). The final program checks every modulus from 2 through 800 by complete enumeration and by the lifting rule. Compare [the lifting check](rechecks/lift_counts.txt).
