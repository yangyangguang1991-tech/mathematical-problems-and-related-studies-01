# Reproducing PC-MPRS-01-220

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
pdflatex -no-shell-escape -halt-on-error related-216.tex
pdflatex -no-shell-escape -halt-on-error related-216.tex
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

From the extracted entry directory use Python 3.11 or later with assertions enabled. The tests use the standard library.

~~~sh
python -B rechecks/local_means.py
python -B rechecks/signed_counts.py
~~~

Compare [local_means.txt](rechecks/local_means.txt), [signed_counts.txt](rechecks/signed_counts.txt). The local test enumerates complete periods with fixed valuation caps and compares exact multiplicities to the probabilities in the proof. It checks the number of roots also at primes dividing the discriminant. The signed product checks the truncation formula and the sign reversal for length four. For the two lengths with 886 decimal digits and the search through length 2000, use the commands below.

~~~sh
python -B support/set-01/verify_witnesses.py
python -B support/set-02/verify_transition.py
~~~

The witness routine reconstructs the integers and checks the ten signs against [witnesses.json](support/set-01/witnesses.json). The other routine checks 2176 coefficients and reports the first examples of the maximal finite delay in each class.
