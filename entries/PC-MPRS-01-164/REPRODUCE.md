# Reproducing PC-MPRS-01-164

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

### Additional results

From the entry directory use Python 3.11 or later with assertions enabled.

~~~sh
python -B rechecks/laws.py
python -B rechecks/directions.py
~~~

The [law calculation](rechecks/laws.txt) constructs successor states from two integer iterates. It checks the canonical table of generating functions and rational expectations, the depth and denominator bounds, all interval choices up to modulus 21 on the indicated test states, and the noninterval repeatable words for odd moduli from 9 to 201.

The [direction calculation](rechecks/directions.txt) uses exact integer multiplicities in the finite distributions of unmerged triples. An independent calculation from integer inputs checks the first few time slices for each case. It prints the exact rational endpoints and the outward decimal bounds in the second supplement. Neither program needs a random generator or a numerical approximation of a Brownian path.
