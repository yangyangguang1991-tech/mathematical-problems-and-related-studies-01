# Reproducing PC-MPRS-01-056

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

Use Python 3.11 or later from this directory with assertions enabled.

~~~sh
python -B rechecks/recurrences.py
~~~

Compare the [four sets of bounds, ratios, vector sizes, periods and exceptions](rechecks/recurrences.txt). The program tests the rational remainder vectors for all exponent pairs permitted by the stated conjugate bounds. The integer state vectors at two specified times must have identical finite supports, with the displayed difference at every finite entry. The additive recurrence then covers all later arguments.
