# Reproducing PC-MPRS-01-157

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
pdflatex -no-shell-escape -halt-on-error support-02.tex
pdflatex -no-shell-escape -halt-on-error support-02.tex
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

#### Quadratic weighting

Run these additional checks from the entry directory with assertions enabled. They use Python 3.11 or newer and only the standard library.

~~~sh
python -B rechecks/check_ranges.py
python -B rechecks/excess.py
python -B rechecks/weights.py
~~~

The first checks the printed Pell identities, the large-parameter estimates at their endpoints and every input through time thirteen for non-Mersenne multipliers below 64. The second checks the integer products and prime certificates in [indices.json](rechecks/indices.json) before enumerating the six reverse graphs. The third recomputes the probability bounds, including the finite superharmonic corrections. Allow several minutes and sufficient memory for large dictionaries. Compare the [direct check](rechecks/check_ranges.txt), [reverse graphs](rechecks/excess.txt) and [probability estimates](rechecks/weights.txt). The graph programs and the product identities are also distributed in [the even-step paper](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-149).

### Testing the four-term identity

Run `python -B rechecks/four_terms.py` with Python 3.11 or later and assertions enabled. The standard library suffices. Compare [the exact output](rechecks/four_terms.txt). It checks the grouping identity through total degree 24 and tests all 589,760 triples with $1\le m<a\le96$ and $1\le\ell\le2a$. These tests include values of ell larger than a. They do not replace the argument about arbitrary polynomial degree or the proof of finiteness.
