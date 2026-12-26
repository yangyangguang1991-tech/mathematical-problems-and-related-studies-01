# Reproducing PC-MPRS-01-137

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

- [code/extremal/check.py](code/extremal/check.py)

The calculation list is in [COMMANDS.json](COMMANDS.json). The runner stops at the first nonzero exit code. Some exhaustive checks may take several minutes.

### Additional results

From the entry directory, use Python 3.11 or later with assertions enabled.

~~~sh
python -B rechecks/endpoints.py
~~~

The program enumerates all disjoint open families on integer grids of denominators 2 through 18, including touching intervals. It computes sum constraints by recording the largest upper sum at each lower sum. All mass comparisons use rational products. A second test checks the shortened-interval example through m = 50. These experiments test finite geometric statements only. Compare the [recorded output](rechecks/endpoints.txt).
