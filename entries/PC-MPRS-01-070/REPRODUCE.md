# Reproducing PC-MPRS-01-070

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

Use Python 3.11 or newer, with assertions enabled. Run from this entry directory.

~~~sh
python -B rechecks/maps.py
python -B rechecks/cubic.py
python -B rechecks/exclusion.py
~~~

The first [output](rechecks/maps.txt) covers the six rational functions, their exceptional set and the two resultants in Section 3. The second [output](rechecks/cubic.txt) checks the cubic approximation and 417 auxiliary intervals. The third [output](rechecks/exclusion.txt) records the elimination of all exponent vectors for two or three occurrences of R4. The algorithms and the interpretation of the computations are in Sections 2, 5 and 7.

For the enclosure through depth 34 and the cases with at most one occurrence, run [square_bound.py](support/set-01/square_bound.py) and [square_orbit_followup.py](support/set-01/square_orbit_followup.py) as in [the supplement](SUPPORT.md). The proofs of the two-adic restriction and the other exclusions are in [the accompanying note](papers/support-01.txt).
