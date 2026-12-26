# Reproducing PC-MPRS-01-198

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

From the extracted entry run the standard-library check with Python 3.11 or newer and assertions enabled.

~~~sh
python -B rechecks/laurent.py
~~~

Compare [the standard output](rechecks/laurent.txt). The program uses the Ramanujan differential system through index 48 and the coefficient formula through 24. It checks reduced fractions, prime residues, finite differences and the first eight printed values.

For the separate exact series reversion use a Python environment containing python-flint 0.8.0. The recorded run used Python 3.12.

~~~sh
python -B rechecks/laurent.py --long
~~~

Compare [the extended output](rechecks/laurent-long.json). It includes the digest of 400 exact rows and checks all 79800 distinct pairs and 48000 split-prime residues. The finite test does not prove the valuation or asymptotic statements.
