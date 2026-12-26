# Reproducing PC-MPRS-01-150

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

### Additional results

Use Python 3.11 or later with assertions enabled, from the entry directory. These checks require only the standard library. Keep the recorded output files intact for comparison.

~~~sh
python -B rechecks/effective.py
python -B rechecks/paircheck.py
python -B rechecks/centered.py
python -B rechecks/early.py
~~~

The [enclosure examples](rechecks/effective.txt) give exact finite calculations. Large upper endpoints can be encoded as a coefficient times a base raised to the indicated exponent. The [physical trajectory check](rechecks/paircheck.txt) replays both iterates directly, including 28,727 inputs over the tested depths in six examples and 364 more in a weak drift example. It reads the local effective.txt. The [centered calculation](rechecks/centered.txt) compares finite pair equations with direct enumeration.

The [threshold test](rechecks/early.txt) uses the local finite.py with the earlier threshold, then obtains three consecutive averages for each of eleven families directly from 26,177 residue words. It checks all six pair values used in the denominator example.

These are finite tests of the implementation and examples. The limiting arguments require the proofs in the papers.
