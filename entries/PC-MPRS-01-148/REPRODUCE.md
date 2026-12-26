# Reproducing PC-MPRS-01-148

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

From the entry directory, use Python 3.11 or later with assertions enabled.

~~~sh
python -B rechecks/sample.py
~~~

The first part uses rational inequalities to check the exponential margins. The second part draws tables with a fixed seed, builds words by reverse search and replays each successful word from three different integer starts. It restricts both paths to the same branch type and imposes an intermediate size cap. A missed target is inconclusive. Small moduli illustrate the reductions and do not test the unspecified asymptotic threshold. Compare the [recorded output](rechecks/sample.txt).
