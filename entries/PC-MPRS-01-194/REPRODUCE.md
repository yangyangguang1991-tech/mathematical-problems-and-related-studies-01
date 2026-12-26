# Reproducing PC-MPRS-01-194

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
pdflatex -no-shell-escape -halt-on-error support-02.tex
pdflatex -no-shell-escape -halt-on-error support-02.tex
~~~

After the second pass, check that all cross-references resolve and that the fonts contain every symbol.

## Calculations

### Supplementary programs

See [the list of files and commands](SUPPORT.md) for a separate record of these calculations.

From the entry directory, use the following commands. The second includes all optional commands in [SUPPORT.json](SUPPORT.json). Each command runs in a temporary directory with a fresh copy of its own input files.

~~~sh
python -B run_support.py
python -B run_support.py --all
~~~

### Companion programs

The checks below accompany the enclosed arguments. Run each command from the entry directory in a fresh copy, using Python 3.11 or later with assertions enabled. 

[spectrum_test.py](additional/spectrum_test.py)

~~~sh
cd additional
python -X utf8 -B spectrum_test.py
~~~

[exact_test.py](additional/exact_test.py)

~~~sh
cd additional
python -X utf8 -B exact_test.py
~~~

### Additional results

From the entry directory use Python 3.11 or later with assertions enabled and Node.js 18 or later.

~~~sh
python -B rechecks/row_words.py
node rechecks/collisions.js
python -B rechecks/independent.py
python -B rechecks/thresholds.py
~~~

Compare [row differences](rechecks/row_words.txt) and [the collision search](rechecks/collisions.txt). The first computation generates words in the two matrix generators independently of the divisor formula. The second implements the finite part of the appendix on pairs of adjacent jumps, using exact integer checks for all candidate products. Both computations are offline. The asymptotic conclusions use the mathematical arguments in the papers.

Compare [the independent matrix enumeration](rechecks/independent.txt) and [the threshold tests](rechecks/thresholds.txt). The latter uses both files in support/set-01. It compares exact rational weights with enumeration at finite prime powers, tests the conditional mark at 35 and checks both strict and weak gap thresholds. Repeated prefixes are counted each time.
