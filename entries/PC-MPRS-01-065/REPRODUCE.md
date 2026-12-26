# Reproducing PC-MPRS-01-065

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

- [code/verify_oller_grau26.py](code/verify_oller_grau26.py)
- [code/verify_oller_grau26_digits.py](code/verify_oller_grau26_digits.py)

The calculation list is in [COMMANDS.json](COMMANDS.json). The runner stops at the first nonzero exit code. Some exhaustive checks may take several minutes.

### Supplementary programs

See [the list of files and commands](SUPPORT.md) for a separate record of these calculations.

### Additional results

The two short programs for exponent 2309 check a single witness. To check minimality over all squarefree bases, run the longer computation with Python 3.11 or later and assertions enabled.

~~~sh
python -B rechecks/least_exponent.py
~~~

The program recomputes the candidate set from the proof, evaluates all 55170 digit sums and compares all 242 records with the [ordered table](rechecks/exceptions.csv). It reads the table only after completing the enumeration. Compare its [summary](rechecks/least_exponent.txt). The file columns are the exponent, base, largest prime factor, digit sum and truncation error. The range ends at exponent 2309. No inference about the smallest base over unbounded exponents is intended.
