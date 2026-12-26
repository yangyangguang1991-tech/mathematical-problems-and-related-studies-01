# Reproducing PC-MPRS-01-087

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

From the extracted entry directory use Python 3.11 or later with assertions enabled. The tests use the standard library.

~~~sh
python -B rechecks/progressions.py
python -B rechecks/verify_primes.py
~~~

Compare [progressions.txt](rechecks/progressions.txt), [verify_primes.txt](rechecks/verify_primes.txt). The first program uses exact finite differences and recurrences. The second uses [the small-prime data](rechecks/pratt.json) and [the 77 witness files](WITNESSES.md). Each file contains the exponent, length, positive starting term, proposed prime and proof. Each elliptic step contains a modulus, trace parameter, cofactor, curve coefficient and point. The checker reconstructs the constant coefficient from the point, verifies the complete chain and reports each start and bit length. Allow several minutes for this command.
