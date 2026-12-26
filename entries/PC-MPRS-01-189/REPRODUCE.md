# Reproducing PC-MPRS-01-189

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

### Additional results

Use Python 3.11 or later with assertions enabled and Node.js 18 or later. Run in the extracted entry folder.

~~~sh
python -B rechecks/exception_check.py
node rechecks/exception_test.js
python -B rechecks/rigid.py
~~~

The first program rebuilds and compares [the entire certificate](support/set-01/exception_certificate.json), including all 2,004 witnesses. It can take a minute. Compare [the Python output](rechecks/exception_check.txt) and [the independent JavaScript summary](rechecks/exception_test.txt). The second implementation uses prefix sums to filter intervals and constructs its own witnesses. Different witnessing intervals for the same prime are allowed. It uses exact BigInt products when checking the congruences. The [prime-power test](rechecks/rigid.txt) checks the additional statement for unit products and a cofactor dividing six. It compares the criterion with direct enumeration at the listed prime powers up to modulus 2,600, omitting the cube of three.
