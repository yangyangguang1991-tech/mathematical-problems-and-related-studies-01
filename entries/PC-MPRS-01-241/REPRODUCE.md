# Reproducing PC-MPRS-01-241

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

- [code/dickman_records/certificate.py](code/dickman_records/certificate.py)
- [code/dickman_records/distinct.py](code/dickman_records/distinct.py)
- [code/dickman_records/rank.py](code/dickman_records/rank.py)

The calculation list is in [COMMANDS.json](COMMANDS.json). The runner stops at the first nonzero exit code. Some exhaustive checks may take several minutes.

### Supplementary programs

See [the list of files and commands](SUPPORT.md) for a separate record of these calculations.

From the entry directory, use the following commands. The second includes all optional commands in [SUPPORT.json](SUPPORT.json). Each command runs in a temporary directory with a fresh copy of its own input files.

~~~sh
python -B run_support.py
python -B run_support.py --all
~~~

### Additional results

Run the following from this entry directory with Python 3.11 or later. Only the standard library is required.

~~~sh
python -B rechecks/independent.py
~~~

Compare standard output with [the recorded result](rechecks/independent.txt).

The independent program works with labelled permutations. At cycle length j and size n the increment is the count on n minus j labels multiplied by n! divided by j times (n-j)!. Updating in descending order prevents a repeated cycle length. The three rational values and endpoint comparisons hold through 550. The interval comparison uses the monotonicity of the ratio of two positive affine factors before squaring. The longer finite calculation and analytic tail in the manuscript remain necessary.
