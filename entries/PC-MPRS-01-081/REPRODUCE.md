# Reproducing PC-MPRS-01-081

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

- [code/verify_shifted_congruence.py](code/verify_shifted_congruence.py)

The calculation list is in [COMMANDS.json](COMMANDS.json). The runner stops at the first nonzero exit code. Some exhaustive checks may take several minutes.

### Additional results

Use Python 3.11 or later with assertions enabled in the extracted directory.

~~~sh
python -B rechecks/heights.py
~~~

Compare the [output](rechecks/heights.txt). The exact-integer calculation uses the original positive binomial sums through index 624. It checks the inner rows, the first possible nonzero digit of the difference, descent for the companion sequence, exact valuations for n = 2 and the reduction to the combined height. A second calculation uses modular arithmetic on the original sums through index 2400. For each of p = 3, 5 and 7 it tests all multipliers from 1 through p^2 at heights one and two. It compares the differences with the digit formulas before counting the two sets in Section 5. The first-height program in [code](code/verify_shifted_congruence.py) also goes through the primes up to 43. No proof assistant is required for these finite checks.
