# Reproducing PC-MPRS-01-159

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

From the entry directory, use the following commands. The second includes all optional commands in [SUPPORT.json](SUPPORT.json). Each command runs in a temporary directory with a fresh copy of its own input files.

~~~sh
python -B run_support.py
python -B run_support.py --all
~~~

### Additional results

Run in the entry directory with Python 3.11 or later. Leave assertions enabled.

~~~sh
python -B rechecks/ternary_layers.py
python -B rechecks/signed_offsets.py
python -B rechecks/digits_threshold.py
~~~

Compare [the ternary counts](rechecks/ternary_layers.txt), [pair and exit tests](rechecks/signed_offsets.txt) and [the missing-digit tests](rechecks/digits_threshold.txt). The first uses a reverse graph for the ternary seed, then checks the true lifted residues and the recovery sizes. The second compares direct iterates and the sorted pair process, the expected gap identity and realizations of the additional exit in Appendix B. The last tests all nonempty hole sets through b equal to nine near the new threshold and all terminal residue classes through b equal to four. These are exact finite checks. The asymptotic law relies on the proof in Appendix B.
