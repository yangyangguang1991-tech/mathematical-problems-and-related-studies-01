# Reproducing PC-MPRS-01-238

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

- [code/a397607/hampel.py](code/a397607/hampel.py)

The calculation list is in [COMMANDS.json](COMMANDS.json). The runner stops at the first nonzero exit code. Some exhaustive checks may take several minutes.

### Supplementary programs

See [the list of files and commands](SUPPORT.md) for a separate record of these calculations.

From the entry directory, use the following commands. The second includes all optional commands in [SUPPORT.json](SUPPORT.json). Each command runs in a temporary directory with a fresh copy of its own input files.

~~~sh
python -B run_support.py
python -B run_support.py --all
~~~

### Additional results

From the extracted entry directory use Python 3.11 or later with assertions enabled. The tests use the standard library.

~~~sh
python -B rechecks/starts.py
~~~

Compare [starts.txt](rechecks/starts.txt). The program computes the local exceptions from the valuations of the actual powers. It also checks the support of the mixed finite differences and their summatory identity. To compare the full source tables, save [Greubel's table](https://oeis.org/A185358/b185358.txt) and [Zumkeller's table](https://oeis.org/A185359/b185359.txt) under their original names. The optional command below also writes a corrected table to a new file. It refuses to overwrite an existing file.

~~~sh
python -B rechecks/starts.py --original b185358.txt --nonperiodic b185359.txt --write corrected.txt
~~~

The source table SHA-256 digests are cbb8cddf0eb6a02b951cedf962a817f07f0c71c7fda5317dbfcbf0ee79879567 and 3cd6cfbfbaae742c9e1dd2809515e817b293c1ef62eb83ee26d105c1f0f86f82 respectively. The default command needs neither file.
