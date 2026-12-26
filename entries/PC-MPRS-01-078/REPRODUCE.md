# Reproducing PC-MPRS-01-078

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

- [code/verify_tetration.py](code/verify_tetration.py)

The calculation list is in [COMMANDS.json](COMMANDS.json). The runner stops at the first nonzero exit code. Some exhaustive checks may take several minutes.

### Additional results

From this entry run `python -B rechecks/tower_graphs.py` and compare with the [output](rechecks/tower_graphs.txt). It constructs the map by successive multiplication for every even base from 4 to 100 and precision from 1 to 9 for which the modulus is at most 200,000. The test finds the fixed points, follows every starting class, checks the even and odd cases separately, and compares each cumulative count to the formula. It covers 143 graphs and 2,367,588 starting classes.

Additional test for fibers using Python 3.11 or later with assertions enabled.

~~~sh
python -B rechecks/fibers.py
~~~

The program verifies the cardinalities, all fiber sizes and the congruence classes describing each fiber of every iterate, including the two parity classes just before the map becomes constant. See the [output](rechecks/fibers.txt).
