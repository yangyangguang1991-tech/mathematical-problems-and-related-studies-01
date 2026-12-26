# Reproducing PC-MPRS-01-066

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

### Supplementary programs

Run the [finite tests](SUPPORT.md) in temporary copies with the included runner.

~~~sh
python -B run_support.py
~~~

### Additional results

Run the following from this entry directory with Python 3.11 or later. Only the standard library is required.

~~~sh
python -B rechecks/independent.py
~~~

Compare standard output with [the recorded result](rechecks/independent.txt).

Modular exponentiation of the three terms gives 60000 successive digits without using the structural word decomposition. The precision is increased if the sum vanishes at the working modulus. Direct string comparisons attain all 46 predicted counts tested, including the two sides of the transitions at lengths 500, 1000 and 1500. A prefix check gives lower bounds on the language size. The upper bounds and limiting frequencies rely on the argument in the paper.
