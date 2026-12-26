# Reproducing PC-MPRS-01-196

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

Run from the extracted entry directory with Python 3.11 or later, with assertions enabled.

~~~sh
python -B rechecks/dyadic.py
python -B rechecks/components.py
python -B rechecks/orientations.py
~~~

Compare [the finite exponents](rechecks/dyadic.txt), [the component tests](rechecks/components.txt) and [the orientation counts](rechecks/orientations.txt). The first program uses integer floor sums through exponent 39, direct enumeration through 18 and rational comparisons for the analytic bound from 38. The second compares the circular gaps for each complete prime power with the ordinary sums. The third enumerates all unit products through modulus 120 and tests the compression of directions on the listed composite moduli. The column four_times_mean is the proposed asymptotic main term. It need not be a probability for a small modulus.
