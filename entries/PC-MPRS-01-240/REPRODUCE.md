# Reproducing PC-MPRS-01-240

[Entry](README.md) · [Sources](REFERENCES.md)

## Requirements

Use a fresh copy of this entry, with Python 3.11 or newer and assertions enabled. Start each group of commands in the entry directory unless a different location is specified. Use the published package versions where specified.

## Typesetting

Run the following commands with pdfLaTeX from a full TeX Live installation. Start in the entry directory.

~~~sh
cd papers
pdflatex -no-shell-escape -halt-on-error manuscript.tex
pdflatex -no-shell-escape -halt-on-error manuscript.tex
pdflatex -no-shell-escape -halt-on-error related-246.tex
pdflatex -no-shell-escape -halt-on-error related-246.tex
pdflatex -no-shell-escape -halt-on-error related-245.tex
pdflatex -no-shell-escape -halt-on-error related-245.tex
~~~

After the second pass, check that all cross-references resolve and that the fonts contain every symbol.

## Calculations

### Primary calculations

Run the supplied calculations on a temporary copy. The runner preserves the distributed files. The scripts include assertions and illustrative computations, whose coverage differs.

~~~sh
python -B run.py
~~~

- [code/dickman_refined/check.py](code/dickman_refined/check.py)
- [code/dickman_refined/constants.py](code/dickman_refined/constants.py)
- [code/dickman_refined/moving.py](code/dickman_refined/moving.py)
- [code/dickman_refined/stoploss.py](code/dickman_refined/stoploss.py)

The calculation list is in [COMMANDS.json](COMMANDS.json). The runner stops at the first nonzero exit code. Some exhaustive checks may take several minutes.

### Supplementary programs

See [the list of files and commands](SUPPORT.md) for a separate record of these calculations.

From the entry directory, use the following commands. The second includes all optional commands in [SUPPORT.json](SUPPORT.json). Each command runs in a temporary directory with a fresh copy of its own input files.

~~~sh
python -B run_support.py
python -B run_support.py --all
~~~

### Companion programs

The checks below accompany the enclosed arguments. Run each command from the entry directory in a fresh copy, using Python 3.11 or later with assertions enabled. 

[certificate.py](additional/246/certificate.py)

~~~sh
cd additional/246
python -X utf8 -B certificate.py
~~~

### Additional results

From the extracted entry directory use Python 3.11 or later with assertions enabled. The tests use the standard library.

~~~sh
python -B rechecks/single240.py
~~~

Compare [single240.txt](rechecks/single240.txt). This check uses the exact moment recurrence for the Dickman law and the integer moment recurrence for the Bernoulli sum. Consecutive Taylor polynomials bound the tilted moments at intensity 1/4. All signs at counts 0 through 20 are checked for every input size up to 60. The proof of the full range is in Section 5.
