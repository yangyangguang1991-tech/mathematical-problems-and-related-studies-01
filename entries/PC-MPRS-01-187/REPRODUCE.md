# Reproducing PC-MPRS-01-187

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

With Python 3.11 or later and assertions enabled, run the following from the entry directory.

~~~sh
python -B rechecks/intersections.py
~~~

[Expected output](rechecks/intersections.txt). The polynomial tests use rational arithmetic for 2,275 triples with sample ratios both below and above one. The covering tests use the two defining polynomials and the integer exponent pattern through length 3,000. None of these finite tests is used as a substitute for the proof.
