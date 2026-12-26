# Reproducing PC-MPRS-01-151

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

#### Supplement check

~~~sh
python -B rechecks/windows.py
~~~

The fourth-order calculation in Supplement 2 uses the full range from 16 through 74. This script imports the included prefix enumerator, checks every parameter in that range, verifies 19 polynomial identities by formal coefficient comparison and independently enumerates the representative at 74. The computation can take several minutes. Compare the [recorded result](rechecks/windows.txt).

#### Coefficients for arbitrary offsets

~~~sh
python -B rechecks/offsets.py
~~~

This program enumerates all first classes through 3j + 8 at the four exponents 16, 20, 24 and 32 for offsets from 1 to 64. It tests the times and multiplicities in Supplement 2, Theorem 3, and replays both paths of each witness with integer arithmetic. Compare the [output](rechecks/offsets.txt).
