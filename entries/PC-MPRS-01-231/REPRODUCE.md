# Reproducing PC-MPRS-01-231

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
pdflatex -no-shell-escape -halt-on-error support-03.tex
pdflatex -no-shell-escape -halt-on-error support-03.tex
~~~

After the second pass, check that all cross-references resolve and that the fonts contain every symbol.

## Calculations

### Primary calculations

Run the supplied calculations on a temporary copy. The runner preserves the distributed files. The scripts include assertions and illustrative computations, whose coverage differs.

~~~sh
python -B run.py
~~~

- [code/svinin_spectrum/finite.py](code/svinin_spectrum/finite.py)

The calculation list is in [COMMANDS.json](COMMANDS.json). The runner stops at the first nonzero exit code. Some exhaustive checks may take several minutes.

### Supplementary programs

See [the list of files and commands](SUPPORT.md) for a separate record of these calculations.

From the entry directory, use the following commands. The second includes all optional commands in [SUPPORT.json](SUPPORT.json). Each command runs in a temporary directory with a fresh copy of its own input files.

~~~sh
python -B run_support.py
python -B run_support.py --all
~~~

### Additional results

From the extracted entry directory use Python 3.11 or later with assertions enabled. The tests use the standard library.

~~~sh
python -B rechecks/spectrum.py
~~~

Compare [spectrum.txt](rechecks/spectrum.txt). This check counts units directly for the small local products, enumerates integer divisors for five cutoffs, computes layer counts through 10000, and compares two ways of extracting a coefficient for three overlapping slots. The calculation modulo 101 is a finite test of the coefficient identity. The proof works over the real numbers.

For the complete finite tables, compare the parsed JSON produced by [finite.py](code/svinin_spectrum/finite.py) with [finite.json](support/set-01/finite.json) and [dickman.py](support/set-01/dickman.py) with [dickman.json](support/set-01/dickman.json). The [limiting-constant paper](papers/support-03.pdf) proves the interval bounds used in dickman.py. Use the following commands from the entry directory for a direct comparison.

~~~sh
python -B -c "import json,runpy; f=runpy.run_path('support/set-01/dickman.py'); assert f['certificate']()==json.load(open('support/set-01/dickman.json',encoding='utf-8-sig'))"
python -B -c "import json,runpy; f=runpy.run_path('code/svinin_spectrum/finite.py'); assert f['run']()==json.load(open('support/set-01/finite.json',encoding='utf-8-sig'))"
~~~
