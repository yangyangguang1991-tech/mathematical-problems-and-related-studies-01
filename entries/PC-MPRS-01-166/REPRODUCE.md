# Reproducing PC-MPRS-01-166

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

Use Python 3.11 or later with assertions enabled, from the entry directory. These checks require only the standard library. Keep the recorded output files intact for comparison.

~~~sh
python -B rechecks/effective.py
python -B rechecks/paircheck.py
python -B rechecks/centered.py
python -B rechecks/steps.py
~~~

The [enclosure examples](rechecks/effective.txt) give exact finite calculations. Large upper endpoints can be encoded as a coefficient times a base raised to the indicated exponent. The [physical trajectory check](rechecks/paircheck.txt) replays both iterates directly, including 28,727 inputs over the tested depths in six examples and 364 more in a weak drift example. It reads the local effective.txt. The [centered calculation](rechecks/centered.txt) compares finite pair equations with direct enumeration.

The [independent progression test](rechecks/steps.txt) enumerates all prefixes in 192 small cases, including composite moduli and nonunit steps. It compares the predicted class sizes with actual digit histories and checks the two adaptive choices.

These are finite tests of the implementation and examples. The limiting arguments require the proofs in the papers.
