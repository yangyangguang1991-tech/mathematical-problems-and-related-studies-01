# Reproducing PC-MPRS-01-210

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

Use Python 3.11 or later with assertions enabled from the entry directory.

~~~sh
python -B rechecks/columns.py
~~~

Compare the [output](rechecks/columns.txt). The script enumerates the original partitions through perimeter 24, tests all differences with both indices from 1 through 120, checks total bias and ties, and enumerates marked Dyck paths through semilength 11. The final lines give floating-point diagnostics at three larger perimeters. The asymptotic estimate follows from the contour integral in the paper.
