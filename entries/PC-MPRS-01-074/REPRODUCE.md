# Reproducing PC-MPRS-01-074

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

Run the following from this entry directory with Python 3.11 or later. Only the standard library is required.

~~~sh
python -B rechecks/independent.py
~~~

Compare standard output with [the recorded result](rechecks/independent.txt).

The program computes positive integer powers, then divides by whole powers of the base and tests repetitions in two consecutive residue blocks. It uses positive polynomials satisfying the stated divisibility hypotheses and also includes the cubic for base sixteen. Finite checks cannot prove the converse or the transcendence statement.

Additional test for binomial_periods using Python 3.11 or later with assertions enabled.

~~~sh
python -B rechecks/binomial_periods.py
~~~

This constructs periodic exponent data by finite differences. Each table is checked by evaluating its binomial polynomial, including the extra binary periods at exponents 8, 16, 32 and 64. Further tests use single binomial basis functions and the degree-dependent shift. See the [output](rechecks/binomial_periods.txt).
