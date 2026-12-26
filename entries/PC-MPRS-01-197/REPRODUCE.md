# Reproducing PC-MPRS-01-197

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

Run from the extracted entry directory with Python 3.11 or later, leaving assertions enabled.

~~~sh
python -B rechecks/linear_image.py
python -B support/case-01/verify_sumsets.py --dyadic-through 12 --out full.json
~~~

Compare the first output with [the linear-form counts](rechecks/linear_image.txt). The program imports the unit-product table from this entry. Its comparison builds reachable pairs directly from all residues, including zero. The second command requests two more powers of two than the default test. Compare the parsed JSON with [the extended record](rechecks/extended197.json), including the finite-field template check.
