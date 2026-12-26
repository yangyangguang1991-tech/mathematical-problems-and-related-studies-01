# Reproducing PC-MPRS-01-047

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

- [code/spectrum/check.py](code/spectrum/check.py)
- [code/spectrum/gamma.py](code/spectrum/gamma.py)

The calculation list is in [COMMANDS.json](COMMANDS.json). The runner stops at the first nonzero exit code. Some exhaustive checks may take several minutes.

### Additional results

Use Python 3.11 or newer with assertions enabled, from the extracted entry directory.

~~~sh
python -B rechecks/forest.py
python -B code/spectrum/gamma.py
~~~

Compare [the reference output](rechecks/forest.txt) for the first program. The second prints the strict interval for the traversal exponent. Vertex costs are exponentiated and compared as rational products. Direct searches over all subsets of nonisolated vertices check the dynamic program. Tree counts include each visited node and each progression term tested. The example at 41041 gives three reports of one integer in W. The example at 825265 gives four. These checks concern the specified traversal and do not time a separate implementation.
