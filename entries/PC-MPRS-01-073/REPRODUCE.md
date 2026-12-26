# Reproducing PC-MPRS-01-073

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

With Python 3.11 or newer and assertions enabled, run

~~~sh
python -B rechecks/shifts.py
~~~

Compare standard output with [the recorded output](rechecks/shifts.txt). The program independently extracts residues by doubling the inspected precision. It checks the divisor matrix in Section 5 and nearby shifts in nine bases for maximal total widths from 2 to 12. At nearby positions only the last sampled value of h is used. The tests do not certify a limit or an application of the Subspace Theorem.
