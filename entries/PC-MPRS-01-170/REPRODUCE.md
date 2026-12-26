# Reproducing PC-MPRS-01-170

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
pdflatex -no-shell-escape -halt-on-error related-178.tex
pdflatex -no-shell-escape -halt-on-error related-178.tex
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

### Companion programs

The checks below accompany the enclosed arguments. Run each command from the entry directory in a fresh copy, using Python 3.11 or later with assertions enabled. 

The stopping calculation uses NumPy (tested with 2.3.5). The 30-bit calculation generates the upper levels in bounded blocks. Run the cases sequentially.

[bounds.py](additional/bounds.py)

~~~sh
cd additional
python -X utf8 -B bounds.py
~~~

[stopping.py](additional/stopping.py)

~~~sh
cd additional
python -X utf8 -B stopping.py 23 2269818 10000000
~~~

[stopping.py](additional/stopping.py)

~~~sh
cd additional
python -X utf8 -B stopping.py 28 23149167 100000000
~~~

[stopping.py](additional/stopping.py)

~~~sh
cd additional
python -X utf8 -B stopping.py 29 232 1000
~~~

[streaks.py](additional/streaks.py)

~~~sh
cd additional
python -X utf8 -B streaks.py
~~~

### Additional results

Run the following commands from the entry folder with Python 3.11 or later, using only the standard library. Keep assertions enabled.

~~~sh
python -B rechecks/onyx_depth.py
python -B rechecks/projections.py
python -B support/set-02/law.py --long
~~~

The [depth log](rechecks/onyx_depth.txt) gives the nine rows of the rounding certificate and tests the first 100,000 onyxes. Its breadth-first search computes distances to the first 1,000 beads without imposing an upper bound on the vertices visited. The [projection log](rechecks/projections.txt) tests down-step inequalities, the forced two-round prefixes and selected finite residue estimates. The decimal enclosure uses rational series bounds. These checks do not verify the ineffective Diophantine assertion by enumeration.

The final command regenerates the four height samples, including integer totals and sums of squares. For each bit length k, divide the mean by k and divide the population standard deviation by the square root of k. All sampled input strings are generated locally.

For constant intervals, run both commands with assertions enabled.

~~~sh
python -B rechecks/interval.py
python -B rechecks/potential.py
~~~

The [interval construction](rechecks/interval.txt) includes the starting bead, the common endpoint and the cost of each part of the route. The [integer certificate](rechecks/potential.txt) gives the cumulative charges over one period. It tests all three lifts for every residue in each state and checks the logarithmic constants by rational inequalities. The ten-million-bead record table is reproduced by the separate command for streaks.py.

Additional test for stopping_scores using Python 3.11 or later with assertions enabled.

~~~sh
python -B rechecks/stopping_scores.py
~~~

The small-budget check compares direct enumeration of admissible words with a two-state recursion for every input through 14 bits. For the larger budget this script checks the histogram size, score inequalities and rational conversion only. The exact 30-bit score requires the separate full run below.

~~~sh
python -B additional/stopping.py 30 233 1000
python -B support/set-01/experiment.py --long
~~~

Run the first command with NumPy on a 64-bit system. The program stores the first 22 levels and generates higher levels in blocks of at most 65,536 states. It reports the score 1255928852. The second command gives the samples behind Section 14. Divide each count in the four-element vector by its row's sample size. See the [output](rechecks/stopping_scores.txt).
