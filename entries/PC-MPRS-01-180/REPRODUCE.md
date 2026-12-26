# Reproducing PC-MPRS-01-180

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

- [code/ide_joint/check_roots.py](code/ide_joint/check_roots.py)
- [code/ide_joint/cyclotomic_products.py](code/ide_joint/cyclotomic_products.py) with --check

The calculation list is in [COMMANDS.json](COMMANDS.json). The runner stops at the first nonzero exit code. Some exhaustive checks may take several minutes.

### Supplementary programs

See [the list of files and commands](SUPPORT.md) for a separate record of these calculations.

From the entry directory, use the following commands. The second includes all optional commands in [SUPPORT.json](SUPPORT.json). Each command runs in a temporary directory with a fresh copy of its own input files.

~~~sh
python -B run_support.py
python -B run_support.py --all
~~~

### Scope of the two matrix calculations

The [root-vector program](code/ide_joint/check_roots.py) checks finite phase configurations. The [cyclotomic program](code/ide_joint/cyclotomic_products.py) checks composition, the Möbius coordinates, telescoping and prefix ranks. Both are run by the standard command. The support copy of the root-vector program has the same digest. Its execution is a repeat of the same test.
