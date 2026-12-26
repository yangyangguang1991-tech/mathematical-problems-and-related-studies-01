# Reproducing PC-MPRS-01-069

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

Run with assertions enabled.

~~~sh
python -B rechecks/words.py
~~~

The [shift histogram and selected counts](rechecks/words.txt) use all 499 nonzero shifts of the length-500 template and all 4500 positions of the circular word. The program asserts the formulas for every length from one through 100, plus selected longer lengths. The recurrence gives the remaining lengths.
