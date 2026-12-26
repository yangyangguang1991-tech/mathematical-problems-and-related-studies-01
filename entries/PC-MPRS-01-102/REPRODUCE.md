# Reproducing PC-MPRS-01-102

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

### Certificate checks

The [constructor](appendix/verify.py) treats prescribed counts on the whole real line. The five-term construction gives even counts. Six or more terms allow either parity. The construction and its hypotheses are given in [PC-MPRS-01-124](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-124), [Prescribing the number of simple real zeros with integer coefficients](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/blob/v1.0.0/entries/PC-MPRS-01-124/papers/support-01.pdf). The [certificate checker](appendix/certificates.py) compares eleven certificates and two exceptional examples, then checks a derivative calculation. These finite tests do not establish a general bound outside the stated hypotheses.

Use Python 3.11 or newer with assertions enabled.

~~~sh
cd appendix
python -B certificates.py
~~~

### Additional results

Run the following from the entry directory with Python 3.11 or later and assertions enabled.

~~~sh
python -B rechecks/realzeros.py
~~~

The [expected output](rechecks/realzeros.txt) covers exact derivative values, the sign change in the cubic at odd integer times, reduction in the Tribonacci field, and the five-term product identity. The sample checks of the two parity formulas use 41 integer frequencies. The analytic exclusion of other real zeros and the transcendence input require the arguments in the papers.

### Seven simple real zeros

From the extracted entry directory run `python -B rechecks/seven.py` with Python 3.11 or later and assertions enabled. Only the standard library is needed. Compare [the recorded output](rechecks/seven.txt). The program checks the polynomial identities, the centers of the five isolating disks and the complete finite interval partition in Theorem C of the main paper. The estimates for the rounding error and the tails are in that paper.

### Column choices for fixed frequencies

~~~sh
python -B rechecks/columns.py
~~~

Run the [column calculation](rechecks/columns.py) from the entry directory and compare the header and all eight rows with [the table](rechecks/columns.txt). Each row gives the pattern and the numbers of exponent vectors, lines, regions and sign changes. The final column gives the resulting upper bound. The first enumeration assigns a label to every row. The second fixes the column permutation first and collects signed products using independent symbols for the coefficients and their conjugates. Equality of the two sets here concerns formal supports. Specializing coefficients or real parts can reduce the number of distinct terms. The program samples the open intervals of each line on both sides and compares the number of distinct orders with a separate region count. Maximizing sign changes over these orders gives the final column. No lower bound on the number of zeros follows from this calculation.
