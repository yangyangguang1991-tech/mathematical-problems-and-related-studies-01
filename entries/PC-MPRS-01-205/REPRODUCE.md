# Reproducing PC-MPRS-01-205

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

Run Python 3.11 or later with assertions enabled in the extracted directory.

~~~sh
python -B rechecks/signs.py
~~~

Compare the [output](rechecks/signs.txt). Euler's recurrence and the numerator of the regular partition series provide exact coefficients through 12000. A second enumeration by allowed parts checks the first 301 coefficients of each series. The script tests the two character formulas, the divisor sums, both numerical counterexamples, admissible primes and counterexamples off the multiples of each excluded prime through 113.
