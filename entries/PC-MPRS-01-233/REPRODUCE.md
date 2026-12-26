# Reproducing PC-MPRS-01-233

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
python -B rechecks/layers.py
~~~

Compare [layers.txt](rechecks/layers.txt). The program compares the joint distribution of four truncated valuations on all units satisfying each progression with the proposed product law. It uses slopes one through four, offsets from minus five to five, and all reduced classes of modulus at most eight. This includes zero offsets and congruences with extra prescribed powers.
