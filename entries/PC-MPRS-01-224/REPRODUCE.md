# Reproducing PC-MPRS-01-224

[Entry](README.md) · [Sources](REFERENCES.md)

## Requirements

Use a fresh copy of this entry, with Python 3.11 or newer and assertions enabled. Start each group of commands in the entry directory unless a different location is specified. Use the published package versions where specified.

## Typesetting

Run the following commands with pdfLaTeX from a full TeX Live installation. Start in the entry directory.

~~~sh
cd papers
pdflatex -no-shell-escape -halt-on-error manuscript.tex
pdflatex -no-shell-escape -halt-on-error manuscript.tex
pdflatex -no-shell-escape -halt-on-error support-01.tex
pdflatex -no-shell-escape -halt-on-error support-01.tex
~~~

After the second pass, check that all cross-references resolve and that the fonts contain every symbol.

## Calculations

### Primary calculations

Run the supplied calculations on a temporary copy. The runner preserves the distributed files. The scripts include assertions and illustrative computations, whose coverage differs.

~~~sh
python -B run.py
~~~

- [code/verify_hirzebruch_mean.py](code/verify_hirzebruch_mean.py)
- [code/verify_hirzebruch_pointwise.py](code/verify_hirzebruch_pointwise.py)

The calculation list is in [COMMANDS.json](COMMANDS.json). The runner stops at the first nonzero exit code. Some exhaustive checks may take several minutes.

### Additional results

Use Python 3.11 or later with assertions enabled from this directory.

~~~sh
python -B rechecks/capacity.py
~~~

Compare the [expected result](rechecks/capacity.txt). This calculation is shared between [entry 088](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-088) and [entry 224](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-224). The first three functions called in the main block supply the finite part of the odd-value proof in entry 088. They check the two integer inequalities, scan every integer from 2 to 262143 and enumerate the 4367 nontrivial divisors of the twelfth Hirzebruch number in two ways. The last function checks exponent and floor-sum identities and the counterexample at four for entry 224. The asymptotic results are analytic.
