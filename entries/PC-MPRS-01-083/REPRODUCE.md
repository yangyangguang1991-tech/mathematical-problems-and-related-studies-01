# Reproducing PC-MPRS-01-083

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

From the extracted entry directory use Python 3.11 or later with assertions enabled. The tests use the standard library.

~~~sh
python -B rechecks/patterns.py
~~~

Compare [patterns.txt](rechecks/patterns.txt). The check enumerates all subsets of the first nine positive integers, compares period counts with exact avoidance probabilities, and groups patterns by equal weighted sums. The final finite tree tests positivity and prime-block conditions on a small instance. It does not test the asymptotic estimates.
