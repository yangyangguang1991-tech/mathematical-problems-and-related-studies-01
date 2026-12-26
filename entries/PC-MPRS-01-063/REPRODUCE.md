# Reproducing PC-MPRS-01-063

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

Use Python 3.11 or later and enable assertions.

~~~sh
python -B rechecks/blocks.py
python -B rechecks/rows.py
~~~

The [first output](rechecks/blocks.txt) compares the stable periods by forward modular powers and reverse Chinese remaindering. The [second output](rechecks/rows.txt) recomputes the numerator by a binomial expansion along residue classes. Both evaluate the ten phases of the remaining divisibility test. The [calculation note](papers/support-01.md) derives the row weights. The general theorem for unbounded widths relies on the argument in the paper.
