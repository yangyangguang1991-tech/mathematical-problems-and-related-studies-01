# Reproducing PC-MPRS-01-179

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

Use Python 3.11 or later with assertions enabled from the extracted entry directory.

~~~sh
python -B rechecks/singular.py
~~~

Compare [the exact output](rechecks/singular.txt). The program computes both modular identities by formal division and cyclotomic multiplication. It checks the small reduced forms, the seven rational candidates and the bounds used in the conjugate estimate. The independent level-three computation in [the first support directory](support/set-01/verify.py) uses a different expansion. The [theta check](support/case-01/verify_theta.py) verifies a finite list of coefficients only. The top-level verifier checks the archive inventory.
