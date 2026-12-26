# Reproducing PC-MPRS-01-152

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
pdflatex -no-shell-escape -halt-on-error related-167.tex
pdflatex -no-shell-escape -halt-on-error related-167.tex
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

Run these commands from the entry folder in the stated order with Python 3.11 or later. Leave assertions enabled.

~~~sh
python -B rechecks/excess.py
python -B rechecks/layers.py
~~~

The first program verifies exact products and order certificates in [the input data](rechecks/indices.json), generates the complete multiplier ranges and computes the reverse graphs. Compare the [per-multiplier output](rechecks/excess.txt). The second program checks the listed rows with a different traversal, using the same input data. It reads the recorded first output and replays the contributing representatives. The columns of its [output](rechecks/layers.txt) give the excess, number of positive terminal orientations, number of path prefixes, number of direct replays and comparison result. Both programs use only the standard library. Allow several minutes.

Additional test for minima using Python 3.11 or later with assertions enabled.

~~~sh
python -B rechecks/minima.py
~~~

Check the equality representatives, tabulate the reduced paths for multipliers five and nine and replay the two infinite families over the stated finite range. See the [output](rechecks/minima.txt).

Additional test for two_steps using Python 3.11 or later with assertions enabled.

~~~sh
python -B rechecks/two_steps.py
~~~

Verify the independent square sieve and the classes in the related paper on one and two odd steps. See the [output](rechecks/two_steps.txt).
