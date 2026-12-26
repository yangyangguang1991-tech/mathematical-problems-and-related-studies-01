# Reproducing PC-MPRS-01-091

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

### Additional results

With Python 3.11 or later and assertions enabled, run the following in this entry directory.

~~~sh
python -B rechecks/table8.py
python -B rechecks/table8.py --full
~~~

The [default calculation](rechecks/table8.txt) runs through one million. The full calculation reproduces all seven columns through one billion. Use a 64-bit interpreter with at least 1 GiB of available memory for this option. Compare the [first](rechecks/table8-full-1.txt) and [second](rechecks/table8-full-2.txt) full runs. Each run also checks all candidate denominators below 50,000 by a separate test.
