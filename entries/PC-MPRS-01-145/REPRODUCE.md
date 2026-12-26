# Reproducing PC-MPRS-01-145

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

- [code/extremal/check.py](code/extremal/check.py)

The calculation list is in [COMMANDS.json](COMMANDS.json). The runner stops at the first nonzero exit code. Some exhaustive checks may take several minutes.

### Additional results

Run the following command with Python 3.11 or newer and assertions enabled.

~~~sh
python -B rechecks/vertices.py
~~~

Compare with [the exact results](rechecks/vertices.txt). The program uses only rational arithmetic. It enumerates the minimal upper-endpoint combinations that exceed one, solves the resulting vertex equations for all seven nonempty endpoint subsets and compares the two objective functions. Setting the left endpoint equal to the right one records an omitted interval. The program checks the quadratic identity at three rational points after clearing denominators. The classification of the entire efficient set also uses the analytic monotonicity argument in the paper.

Additional test for cutoffs using Python 3.11 or later with assertions enabled.

~~~sh
python -B rechecks/cutoffs.py
~~~

The program checks rational margins in the plateau estimate, the sign bracket at the algebraic transition, the five quadratic comparisons at variable endpoints and 4,145 two-endpoint examples. Some checks are included for comparison with neighboring entries. The geometric estimates and equality arguments require the written proofs. See the [output](rechecks/cutoffs.txt).
