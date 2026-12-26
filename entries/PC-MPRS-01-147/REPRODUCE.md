# Reproducing PC-MPRS-01-147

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

### Additional results

Use the following commands in the extracted entry. The lift programs require NumPy and gmpy2. The other programs require only Python 3.11 or newer. Keep assertions enabled.

~~~sh
python -B rechecks/tables.py
python -B rechecks/sieve/base.py
python -B rechecks/sieve/full.py
python -B rechecks/odd_slices.py
~~~

The [table check](rechecks/tables.txt) compares the printed tables of Part II with the local rules. The small enumeration checks every triple in its indicated range and displays the two trajectories at 21. The full lift compares all 30 records with [the certificate](rechecks/sieve/certificate.json) and can take several minutes. It should end with 30 matched moduli and 757040385 stage inputs. The last program lifts five slices at each of 43 primes. Compare [the 43 rows and the remaining solutions](rechecks/odd_slices.txt). The finite portions are distinct from the analytic continuation and the height argument for the second progression of poles.

### Testing the four-term identity

Run `python -B rechecks/four_terms.py` with Python 3.11 or later and assertions enabled. The standard library suffices. Compare [the exact output](rechecks/four_terms.txt). It checks the grouping identity through total degree 24 and tests all 589,760 triples with $1\le m<a\le96$ and $1\le\ell\le2a$. These tests include values of ell larger than a. They do not replace the argument about arbitrary polynomial degree or the proof of finiteness.
