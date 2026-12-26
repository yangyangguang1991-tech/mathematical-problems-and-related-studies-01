# Reproducing PC-MPRS-01-165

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

From the entry directory run the following with Python 3.11 or later and assertions enabled.

~~~sh
python -B rechecks/ranking.py
~~~

The program imports the two local modules in support/set-01. It checks the finite crossings, regenerates and verifies the stronger small-multiplier bounds and recomputes the intermediate range. It uses only the Python standard library. Allow several minutes and enough memory for large dictionaries. In each small-multiplier row the columns give the multiplier, correction parameter, evaluation depth, number of live corrections, number of predecessors tested and the weighted upper bound multiplied by one billion and rounded up. In each nonzero intermediate row the columns give the multiplier, time, cumulative count and number of states expanded. Compare the [recorded output](rechecks/ranking.txt).
