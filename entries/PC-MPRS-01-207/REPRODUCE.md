# Reproducing PC-MPRS-01-207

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

### Additional results

Run with Python 3.11 or later, assertions enabled, from the entry directory. Only the standard library is needed.

~~~sh
python -B rechecks/spectra.py
python -B rechecks/bias.py
~~~

Compare [the progression output](rechecks/spectra.txt) and [the bias output](rechecks/bias.txt). The first program divides the Euler series through degree 1163263 and independently checks the first 209327 terms by staircase subtraction. It computes both conventions in the [table](rechecks/minima.csv) before comparing them with the file. To regenerate the table in a new file pass the first program the option '--write new.csv'. The last three columns permit negative parameters when the partition argument remains nonnegative. The second program checks parity, representations, the sign calculation, local conditions at valuation two and a rational enclosure for the unrestricted bias. Finite tests do not prove the asymptotics.
