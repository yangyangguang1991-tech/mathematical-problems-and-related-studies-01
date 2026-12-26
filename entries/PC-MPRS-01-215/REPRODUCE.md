# Reproducing PC-MPRS-01-215

[Entry](README.md) · [Sources](REFERENCES.md)

## Requirements

Use a fresh copy of this entry, with Python 3.11 or newer and assertions enabled. Start each group of commands in the entry directory unless a different location is specified. Use the published package versions where specified.

## Typesetting

Run the following commands with pdfLaTeX from a full TeX Live installation. Start in the entry directory.

~~~sh
cd papers
pdflatex -no-shell-escape -halt-on-error manuscript.tex
pdflatex -no-shell-escape -halt-on-error manuscript.tex
pdflatex -no-shell-escape -halt-on-error related-219.tex
pdflatex -no-shell-escape -halt-on-error related-219.tex
~~~

After the second pass, check that all cross-references resolve and that the fonts contain every symbol.

## Calculations

### Additional results

From the extracted entry directory use Python 3.11 or later with assertions enabled. The tests use the standard library.

~~~sh
python -B rechecks/coefficients.py
python -B rechecks/readings.py
~~~

Compare [coefficients.txt](rechecks/coefficients.txt), [readings.txt](rechecks/readings.txt). The program coefficients.py divides finite Euler products over the integers and checks the base, scalar and vanishing congruences for primes through 103 in the indicated ranges and partition indices through 9000. It computes the initial exponents by multiplication of series. The ranges are finite. The program readings.py counts the verbal objects by increasing part size. It checks the discrepancies, the seven-dissection through degree 500, and sample dilations. The last three identities are polynomial certificates by interpolation. After substitution the degrees are bounded by 18 in the first case and 17 in the two quadratic reductions, below the 33 distinct test points.
