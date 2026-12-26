# Reproducing PC-MPRS-01-051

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

### Primary calculations

Run the supplied calculations on a temporary copy. The runner preserves the distributed files. The scripts include assertions and illustrative computations, whose coverage differs.

~~~sh
python -B run.py
~~~

- [code/reliability/dodecagon.py](code/reliability/dodecagon.py)
- [code/reliability/small_graphs.py](code/reliability/small_graphs.py)

The calculation list is in [COMMANDS.json](COMMANDS.json). The runner stops at the first nonzero exit code. Some exhaustive checks may take several minutes.

### Supplementary programs

See [the list of files and commands](SUPPORT.md) for a separate record of these calculations.

From the entry directory, use the following commands. The second includes all optional commands in [SUPPORT.json](SUPPORT.json). Each command runs in a temporary directory with a fresh copy of its own input files.

~~~sh
python -B run_support.py
python -B run_support.py --all
~~~

Additional requirements include Node.js with BigInt support.

### Roles of the five calculations

The two Python files under [reliability](code/reliability/dodecagon.py) check the 12-sided polygon and all matching deletions through six vertices. The first prints 628992 cases and minimum numerator 2538726 over 729000000. The two Node.js files in [Set 01](SUPPORT.md) check the 16-sided polygon and count negative roots through 64. The polygon minimum numerator is 15521766690748634 over 1000000000000000000. The separate [partition program](support/case-01/verify.py) checks the negative counts through 26. Only the polygon calculation is needed in the proof, and either of the two polygon certificates suffices.
