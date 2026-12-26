# Reproducing PC-MPRS-01-086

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

Run `python -B rechecks/joint_factorials.py` from this entry with Python 3.11 or newer. No additional library is required. Compare with the [captured output](rechecks/joint_factorials.txt). The first test partitions the integers through each index, factors the product and compares the gcd, support, squarefree, prime power and powerful criteria through 4,000. It obtains the least factorial index of the integer itself by successive multiplication modulo the index. This supplies a separate check on A074845. The second test sieves divisor counts and uses Legendre's formula to test the factorial index of the divisor product through 250,000. Neither range is used as a proof.
