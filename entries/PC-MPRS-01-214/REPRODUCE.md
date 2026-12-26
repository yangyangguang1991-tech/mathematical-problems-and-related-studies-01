# Reproducing PC-MPRS-01-214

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

Run these checks in the entry directory using Python 3.11 or later with assertions enabled.

~~~sh
python -B rechecks/divisor_gcd.py
python -B rechecks/merca.py
python -B rechecks/phi_gcd.py
~~~

The [higher divisor test](rechecks/divisor_gcd.txt) recomputes small inputs by repeated convolution. It verifies the two factored witnesses for each progression and divisor order. A prefix gcd can be a strict multiple even though each term has the expected divisor. The [residue and norm test](rechecks/merca.txt) checks small representatives against direct terms and compares two ways of counting the proposed union through 8b+r equal to 1,000,001. No finite count verifies the asymptotic. The [totient test](rechecks/phi_gcd.txt) verifies equality of the gcd for the forward range and checks divisibility on a finite two-sided range. A false prefix flag records a gcd that still exceeds the proposed answer at the cutoff. For each such flag the program checks additional explicit terms until equality holds.
