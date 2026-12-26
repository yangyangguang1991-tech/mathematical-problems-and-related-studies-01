# Reproducing PC-MPRS-01-024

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

- [code/quadratic/check-witness.py](code/quadratic/check-witness.py)
- [code/quadratic/count.py](code/quadratic/count.py)

The calculation list is in [COMMANDS.json](COMMANDS.json). The runner stops at the first nonzero exit code. Some exhaustive checks may take several minutes.

### Additional results

Run in this entry with Python 3.11 or later, leaving assertions enabled.

~~~sh
python -B rechecks/trace_counts.py
~~~

Compare [the expected output](rechecks/trace_counts.txt). For the Carmichael numbers through 200000 the calculation uses the applicable equations and compares direct quadratic powers with local trace counts. It also checks seven extra prime coordinates with specified exponents. The regular and exceptional cases for the shifted root are counted separately. These finite comparisons do not test distribution estimates or limiting exponents.
