# Reproducing PC-MPRS-01-229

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

- [code/svinin_spectrum/check_primes.py](code/svinin_spectrum/check_primes.py)

The calculation list is in [COMMANDS.json](COMMANDS.json). The runner stops at the first nonzero exit code. Some exhaustive checks may take several minutes.

### Additional results

From the extracted entry directory use Python 3.11 or later with assertions enabled. The tests use the standard library.

~~~sh
python -B rechecks/residue_blocks.py
python -B rechecks/group_checks.py
~~~

Compare [residue_blocks.txt](rechecks/residue_blocks.txt), [group_checks.txt](rechecks/group_checks.txt). The block tests mark all future arithmetic progressions independently after computing the chosen groups. The root enumeration tests both possible overlap counts. A separate trial uses negative shifts. These finite calculations do not establish the limits. The original program [check_primes.py](code/svinin_spectrum/check_primes.py) generates the first runs, compares an independent trial division prefix, and bounds the reciprocal sum on both sides of one. The second program checks the product inequalities for three groups and expands small rational local products, with and without a marked prime.
