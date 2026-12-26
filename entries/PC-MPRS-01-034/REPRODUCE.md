# Reproducing PC-MPRS-01-034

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

Use Python 3.11 or later with assertions enabled. From this entry run

~~~sh
python -B rechecks/quota_laws.py
~~~

Compare [the expected output](rechecks/quota_laws.txt). The program checks the parity classification through modulus 720, all applicable prefix residues through modulus 96, prime products of lengths three to five drawn from the odd primes below 86, and the weights of ordered draws from a seven-element set. It uses exact integer and rational arithmetic. None of these finite comparisons certifies a limiting formula. The prime distribution estimates are external mathematical inputs.
