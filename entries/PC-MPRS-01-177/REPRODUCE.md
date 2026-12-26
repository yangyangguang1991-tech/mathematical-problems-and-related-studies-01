# Reproducing PC-MPRS-01-177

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

Additional requirements include numpy and gmpy2.

The runner uses only one example modulus for the sieve. The full comparison has its own command in [the supplement](SUPPORT.md).

### Additional results

In the entry directory, run

~~~sh
python -B rechecks/tables.py
python -B rechecks/odd_slices.py
~~~

The first check uses the standard library. It parses the two tables in the main paper and compares them with all 103 listed keys and the coefficient vectors in the executable rules. It checks arithmetic cutoffs and certificate totals. It does not replace the full 30-prime lift in [SUPPORT.md](SUPPORT.md). The second check needs NumPy and gmpy2, imports the local modular filters from support/set-01 and evaluates the five remaining slices using 43 primes. It prints each prime followed by the five final level multipliers, then the input total and the four additional solutions. Compare the [table checks](rechecks/tables.txt) and [slice output](rechecks/odd_slices.txt).

### Testing the four-term identity

Run `python -B rechecks/four_terms.py` with Python 3.11 or later and assertions enabled. The standard library suffices. Compare [the exact output](rechecks/four_terms.txt). It checks the grouping identity through total degree 24 and tests all 589,760 triples with $1\le m<a\le96$ and $1\le\ell\le2a$. These tests include values of ell larger than a. They do not replace the argument about arbitrary polynomial degree or the proof of finiteness.
