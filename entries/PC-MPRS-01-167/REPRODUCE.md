# Reproducing PC-MPRS-01-167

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

From the entry directory, use Python 3.11 or later with assertions enabled.

~~~sh
python -B rechecks/two_steps.py
~~~

Intersect necessary quadratic residue tests for each exponent pair and verify the remaining powers by exact integer square roots. The cap is 2048 on both axes. Replay each admissible pair of words by the original map. Each exceptional output line contains the square parameters and then a list of multiplier, time, least representative and common value. Compare the [recorded output](rechecks/two_steps.txt).
