# Reproducing PC-MPRS-01-058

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

Run with assertions enabled.

~~~sh
python -B rechecks/spectrum.py
~~~

Compare the [rational and quadratic checks](rechecks/spectrum.txt). For all unit classes modulo 2 through 38 the script enumerates endpoint pairs up to 48000 in two ways. It counts pairs with a shared middle or a middle that is itself an endpoint. These counts test the reason for the deletions in the proof. They cannot establish the order of the error term. The algorithm for a general algebraic start is proved to terminate in the paper. The script does not implement a general algebraic number field library.
