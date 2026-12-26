# Reproducing PC-MPRS-01-171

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

### Additional results

Run the following from the entry directory using Python 3.11 or later with assertions enabled.

~~~sh
python -B rechecks/minors.py
~~~

Compare the [output](rechecks/minors.txt). The program raises truncated power series to large integer powers, compares Lucas and reciprocal coefficient formulas, and tests all selected submatrices with the stated six possible positive shifts. It uses fraction-free determinants. It also enumerates cyclic orders and positive integral length assignments of total at most the circumference for two to four points at even circumferences through eight. This includes the repeated-endpoint convention. The examples are finite consistency tests.
