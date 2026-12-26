# Reproducing PC-MPRS-01-089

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

### Reproducing the extension

[Exact checks](extension/verify089.py) · [Output](extension/expected.txt)

From the entry directory run the following commands.

~~~sh
cd extension
python -B verify089.py
~~~

Compare the output of the numbered program with `expected.txt`. Build the paper by running `pdflatex -no-shell-escape Note.tex` twice from this directory with TeX Live. Start the following sections from the entry root.

### Primary calculations

Run the supplied calculations on a temporary copy. The runner preserves the distributed files. The scripts include assertions and illustrative computations, whose coverage differs.

~~~sh
python -B run.py
~~~

- [code/minors.py](code/minors.py)

The calculation list is in [COMMANDS.json](COMMANDS.json). The runner stops at the first nonzero exit code. Some exhaustive checks may take several minutes.

### Additional results

Run the following from this entry directory with Python 3.11 or later. Only the standard library is required.

~~~sh
python -B rechecks/independent.py
~~~

Compare standard output with [the recorded result](rechecks/independent.txt).

An independent Euclidean reduction on the matrix after clearing denominators uses only integer row and column operations. Each pivot must divide the whole remaining submatrix before it is accepted. Dividing by the same denominator recovers every rational factor. All 1989 matrices with size 1 to 9, initial term 1 to 17 and step 1 to 13 agree, including noncoprime parameters.
