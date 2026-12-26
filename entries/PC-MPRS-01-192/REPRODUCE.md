# Reproducing PC-MPRS-01-192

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

Use Python 3.11 or newer with assertions enabled from the extracted entry directory.

~~~sh
python -B rechecks/joint_law.py
~~~

Compare [the recorded results](rechecks/joint_law.txt). The file includes the denominator test, a search through compatible local classes for exact factorial-shift vectors, two differential recurrences, 100000 denominator comparisons and the finite residue tests for the proof of Theorem 1. The output counts choices of labels, which can map to repeated values. The test of the sieve construction imposes the finite congruences only. The proof supplies the avoidance step.
