# Reproducing PC-MPRS-01-053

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

- [code/frequency_classification/outlier.py](code/frequency_classification/outlier.py)
- [code/frequency_classification/verify.py](code/frequency_classification/verify.py)

The calculation list is in [COMMANDS.json](COMMANDS.json). The runner stops at the first nonzero exit code. Some exhaustive checks may take several minutes.

### Supplementary programs

See [the list of files and commands](SUPPORT.md) for a separate record of these calculations.

From the entry directory, use the following commands. The second includes all optional commands in [SUPPORT.json](SUPPORT.json). Each command runs in a temporary directory with a fresh copy of its own input files.

~~~sh
python -B run_support.py
python -B run_support.py --all
~~~

### Additional results

Use Python 3.11 or newer from this directory, with assertions enabled.

~~~sh
python -B rechecks/minimum_order.py
~~~

Compare the [recorded output](rechecks/minimum_order.txt). The script solves the rational moment systems, clears denominators and checks coprimality by specialization at two. The output lists every triple of real exponent, imaginary multiplier and coefficient. The general exclusion of other real zeros uses the Gelfond–Schneider theorem.

### Frequency and position examples

The two commands below illustrate the signed-base construction and the product with prescribed multiplicities. In the first case the coefficients are proportional to minus 364, 1001, minus 924, 286 and 1. In the second there are 28 terms. The product checker in the support folder duplicates the frequency checker and provides no independent evidence.

~~~sh
python -B code/frequency_classification/outlier.py --base 10
python -B code/frequency_classification/verify.py --poly 12,0,16,0,7,0,1 --terms
~~~
