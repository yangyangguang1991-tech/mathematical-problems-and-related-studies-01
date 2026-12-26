# Reproducing PC-MPRS-01-247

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
python -B rechecks/crossing.py
~~~

Compare [crossing.txt](rechecks/crossing.txt). The program uses the divisor convolution, 128 bits of fractional precision with an additional alphabet-dependent scale, a positive exponential series and bounds on both discarded tails. Every comparison uses strict separation. The reported columns give the alphabet size, cutoff, predicted offset and verified offset.
