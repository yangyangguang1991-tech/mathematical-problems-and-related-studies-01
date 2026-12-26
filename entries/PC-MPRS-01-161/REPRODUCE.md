# Reproducing PC-MPRS-01-161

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

### Reproducing the extension

[Exact checks](extension/verify161.py) · [Output](extension/expected.txt)

From the entry directory run the following commands.

~~~sh
cd extension
python -B verify161.py
~~~

The program checks the earliest class by direct prefix enumeration through its first time for m from 5 through 8. It also enumerates pairs backwards from all possible last positions through time 5m - 4 for m from 5 through 48, without using the table in Section 3 or imposing a weight bound. Compare its output with `expected.txt`. Build the paper by running `pdflatex -no-shell-escape Note.tex` twice from this directory with TeX Live. Start the following sections from the entry root.

### Supplementary programs

See [the list of files and commands](SUPPORT.md) for a separate record of these calculations.

From the entry directory, use the following commands. The second includes all optional commands in [SUPPORT.json](SUPPORT.json). Each command runs in a temporary directory with a fresh copy of its own input files.

~~~sh
python -B run_support.py
python -B run_support.py --all
~~~

### Additional results

From the entry directory run both commands with Python 3.11 or later. Only the standard library is used.

~~~sh
python -B rechecks/balanced.py
python -B rechecks/adjacent.py
~~~

Compare standard output with [the exhaustive calculation](rechecks/balanced.txt) and [the witness check](rechecks/adjacent-output.txt). The first program covers every prefix through the claimed minimum for 25 and 29. The second reads [the integer certificates](rechecks/adjacent.txt), iterates each adjacent pair and checks its first balanced time, final value and odd count. The 49 certificates establish existence for every odd multiplier from 3 through 99.

For the minimum times in Section 6 also run the backward search from the entry directory.

~~~sh
python -B rechecks/adjacent.py --first
~~~

The search uses integer arithmetic and may take several minutes. Each of the 49 rows gives the multiplier, the least time and the number of starting classes that attain it. The program stops with an error if it finds any earlier class, fails to recover a supplied witness or returns a duplicate. Compare the first two columns with [the certificate file](rechecks/adjacent.txt).

There are 77 classes in total. The multiplicity is two at 9, 47, 55, 75, 85, 87 and 97, three at 11, 13 and 41, five at 81, six at 49 and seven at 73. It is one for the other 36 multipliers.
