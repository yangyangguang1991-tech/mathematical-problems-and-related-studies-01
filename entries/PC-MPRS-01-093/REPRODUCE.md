# Reproducing PC-MPRS-01-093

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

### Additional results

From the extracted entry directory use Python 3.11 or later with assertions enabled. The tests use the standard library.

~~~sh
python -B rechecks/periods.py
python -B rechecks/finite_bound.py
python -B rechecks/lower.py
python -B rechecks/layers.py
~~~

Compare [periods.txt](rechecks/periods.txt), [finite_bound.txt](rechecks/finite_bound.txt), [lower.txt](rechecks/lower.txt), [layers.txt](rechecks/layers.txt). The lower-bound program uses rational Taylor bounds on the exponential and logarithm. The layer program also checks all 11325 classes for moduli up to 150 using explicit witnesses for the admissible classes, including eleven witnesses above one million. The first program uses generalized CRT and direct sieving. The second recomputes the finite bound by grouped classes, certified primes and outward rounding. Its small examples also use enumeration over a period.
