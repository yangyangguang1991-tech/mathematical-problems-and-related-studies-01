# Reproducing PC-MPRS-01-218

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

From the extracted entry directory use Python 3.11 or later with assertions enabled. The tests use the standard library.

~~~sh
python -B rechecks/pairing.py
~~~

Compare [pairing.txt](rechecks/pairing.txt). For all weights through 34 this program enumerates the partitions in each source, maps them into the corresponding target set, reverses each map and checks for collisions. It also checks the equality sets. The two integer counts of labels are compared through 4095. The parity checks use the alternative 81 checkpoints. To reproduce the threshold table, run the following command.

~~~sh
python -B support/set-01/counts.py
~~~

The output gives the last failure of strictness for each adjacent pair through weight 1500. In order these are 10, 3, 49, 4, 5, 4 and 3. The proof beyond this range uses the stated analytic and combinatorial inputs.
