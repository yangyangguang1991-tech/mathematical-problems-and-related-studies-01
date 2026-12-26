# Reproducing PC-MPRS-01-216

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

### Additional results

From the extracted entry directory use Python 3.11 or later with assertions enabled. The tests use the standard library.

~~~sh
python -B rechecks/signed_counts.py
~~~

Compare [signed_counts.txt](rechecks/signed_counts.txt). This compares the signed partition product with every small triangular remainder used in the test through weight 150, counts the quadratic forms modulo four, and reproduces the four cumulative totals through 100000 by an odd-divisor sieve. The default involution test uses weight 49. To reproduce the larger range stated in the paper, use the following command.

~~~sh
python -B support/set-01/verify_involution.py 52
~~~

The expected counts are 292805 partitions, 138691 opposite-sign pairs and 15423 positive fixed points.
