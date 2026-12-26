# Reproducing PC-MPRS-01-217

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
pdflatex -no-shell-escape -halt-on-error related-204.tex
pdflatex -no-shell-escape -halt-on-error related-204.tex
pdflatex -no-shell-escape -halt-on-error related-208.tex
pdflatex -no-shell-escape -halt-on-error related-208.tex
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

[certify.py](additional/208/certify.py)

~~~sh
cd additional/208
python -X utf8 -B certify.py
~~~

[check_shell.py](additional/208/check_shell.py)

~~~sh
cd additional/208
python -X utf8 -B check_shell.py
~~~

### Additional results

From the extracted entry directory use Python 3.11 or later with assertions enabled. The tests use the standard library.

~~~sh
python -B rechecks/constants.py
~~~

Compare [constants.txt](rechecks/constants.txt). Both evaluations of each value are enclosed separately with rational endpoints. The code uses the Machin formula, positive exponential tails and integer root bracketing. The three series use restricted partitions, ordinary partitions with shifted indices and distinct partitions with triangular shifts. The tails are bounded by the geometric series with ratio twice the nome. The common prefixes have 120 digits after the decimal point. This numerical comparison checks the normalizations. Independence follows from the proof.
