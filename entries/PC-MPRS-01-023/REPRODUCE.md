# Reproducing PC-MPRS-01-023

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

Run the following command from the extracted directory using Python 3.11 or later with assertions enabled.

~~~sh
python -B rechecks/selection.py
~~~

Compare [the expected output](rechecks/selection.txt). The program tests prime-support truncation using inverse first powers, computes all subset probabilities with rational arithmetic and integer labels, and compares direct enumeration of reserve products against multiplication in the group ring. The substitute labels permit exact variance checks. None of these models tests an asymptotic error term or proves the assumed supply of primes.
