# Reproducing PC-MPRS-01-067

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

See [the list of files and commands](SUPPORT.md) for a separate record of these calculations.

From the entry directory, use the following commands. The second includes all optional commands in [SUPPORT.json](SUPPORT.json). Each command runs in a temporary directory with a fresh copy of its own input files.

~~~sh
python -B run_support.py
python -B run_support.py --all
~~~

### Additional results

From the entry directory use Python 3.11 or later with assertions enabled.

~~~sh
python -B rechecks/cubic.py
~~~

The [expected output](rechecks/cubic.txt) gives the count of 417 auxiliary intervals. The program checks the leading error, polynomial coprimality, two consecutive leading minors for each retained degree modulo 10007 and strict coverage of the whole range from 48 to 480. The separate [original calculation](support/set-01/verify.py) checks the other residue tables and compares finite digit examples. Its output is recorded in [the certificate](support/set-01/certificate.json).
