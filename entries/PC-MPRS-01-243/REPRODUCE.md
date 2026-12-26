# Reproducing PC-MPRS-01-243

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

From the extracted entry directory use Python 3.11 or later with assertions enabled. The tests use the standard library.

~~~sh
python -B rechecks/prefix_bound.py
python -B rechecks/pivots.py
python -B rechecks/necklaces.py
~~~

Compare [prefix_bound.txt](rechecks/prefix_bound.txt), [pivots.txt](rechecks/pivots.txt), [necklaces.txt](rechecks/necklaces.txt). The coefficient certificate uses the integer recurrence and directed enclosures for the sign test in Appendix B. It supplements the finite endpoint tests in [finite.py](support/set-01/finite.py). The pivot program compares all comparison counts through size 90. The necklace program encloses the first 161 product coefficients and the tails used for the maximizing site.
