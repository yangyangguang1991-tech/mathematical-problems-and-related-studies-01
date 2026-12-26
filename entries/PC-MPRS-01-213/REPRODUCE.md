# Reproducing PC-MPRS-01-213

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

### Supplementary programs

Run the [finite tests](SUPPORT.md) in temporary copies with the included runner.

~~~sh
python -B run_support.py
~~~

### Additional results

Use Python 3.11 or later with assertions enabled from the entry directory.

~~~sh
python -B rechecks/waves.py
~~~

Compare the [output](rechecks/waves.txt). The prime 2521 has a multiplicative group of order 2520, divisible by each integer through ten. The script verifies primality and the order of the generator. Through weight 120, all the roots in the finite formula of the companion paper lie in that field. The program compares each residue sum with power series division and the whole expansion with the original product. This finite-field test does not prove an equality over the integers.

Use [the original scripts](SUPPORT.md) to compare arithmetic progressions, the coefficient kernel and the interval bounds for ordinary partition values. The radial tests on a finite mesh use floating point.
