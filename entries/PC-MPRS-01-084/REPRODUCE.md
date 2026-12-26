# Reproducing PC-MPRS-01-084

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
python -B rechecks/lower.py
python -B rechecks/layers.py
python -B rechecks/denominators.py
~~~

Compare [lower.txt](rechecks/lower.txt), [layers.txt](rechecks/layers.txt), [denominators.txt](rechecks/denominators.txt). The lower-bound program uses rational Taylor bounds on the exponential and logarithm. The layer program also checks all 11325 classes for moduli up to 150 using explicit witnesses for the admissible classes, including eleven witnesses above one million. The denominator calculation checks von Staudt against the Bernoulli recurrence, the least-index rule, the common-factor inequality and the random sieve expectation for rational test probabilities.
