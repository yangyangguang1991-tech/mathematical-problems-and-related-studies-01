# Reproducing PC-MPRS-01-014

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

- [code/records/bounds.py](code/records/bounds.py)
- [code/records/check-crt.py](code/records/check-crt.py)
- [code/records/check-local.py](code/records/check-local.py)
- [code/records/check.py](code/records/check.py)

The optional independent CRT calculation uses NumPy. With NumPy installed, run <code>python -B run.py --all</code>.

The calculation list is in [COMMANDS.json](COMMANDS.json). The runner stops at the first nonzero exit code. Some exhaustive checks may take several minutes.

### Supplementary programs

See [the list of files and commands](SUPPORT.md) for a separate record of these calculations.

From the entry directory, use the following commands. The second includes all optional commands in [SUPPORT.json](SUPPORT.json). Each command runs in a temporary directory with a fresh copy of its own input files.

~~~sh
python -B run_support.py
python -B run_support.py --all
~~~

The local count program uses the transition witness supplied in its own set. Its path differs from the path in the supporting note.

### Additional results

Run the following from this entry directory with Python 3.11 or later. Only the standard library is required.

~~~sh
python -B rechecks/independent.py
~~~

Compare standard output with [the recorded result](rechecks/independent.txt).

A direct left-to-right evaluation of the two polynomial identities checks the supplied witness. The Jacobi symbol is computed separately using reciprocity. These tests do not bound smaller parameters.
