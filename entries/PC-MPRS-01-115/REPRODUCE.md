# Reproducing PC-MPRS-01-115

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
pdflatex -no-shell-escape -halt-on-error support-03.tex
pdflatex -no-shell-escape -halt-on-error support-03.tex
pdflatex -no-shell-escape -halt-on-error support-04.tex
pdflatex -no-shell-escape -halt-on-error support-04.tex
pdflatex -no-shell-escape -halt-on-error related-098.tex
pdflatex -no-shell-escape -halt-on-error related-098.tex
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

[seven.py](additional/098/seven.py)

~~~sh
cd additional/098
python -X utf8 -B seven.py
~~~

### Additional results

Run from the entry directory with Python 3.11 or later, using the standard library and keeping assertions enabled.

~~~sh
python -B rechecks/gap_bounds.py
~~~

The [recorded output](rechecks/gap_bounds.txt) covers rational enclosures for the strict inequalities of the two-double-root proof, a four-point quadratic example and the count of forced completions by midpoint tests through window length 32. The comparison at the first norm threshold uses 2.201 as a strict rational lower bound for 2 raised to the power 8/7. The tests support the arithmetic in the two multiplicity patterns. They do not establish the local classification at every embedding.

Additional test for window_counts using Python 3.11 or later with assertions enabled.

~~~sh
python -B rechecks/window_counts.py
~~~

This independent enumeration compares the gap test, midpoint completion, multiplicity choices and the ratio series through window size 96. It reconstructs the positive and negative difference rows by the shift and its polynomial inverse and tests the bilateral formulas in a finite range. See the [output](rechecks/window_counts.txt).

#### Degree of the ratio

~~~sh
python -B rechecks/ten.py
~~~

Use Python 3.11 or newer with assertions enabled. The [prime lists](rechecks/ten.py) are embedded in the program. Compare the [output](rechecks/ten.txt). The sieve uses 681 pairs. A surviving degree is only a necessary condition. For the eleven realizable pairs it forces irreducibility of the whole quotient. The remaining pair needs the separate valuation argument. This is a common certificate across the entries containing the degree classification. The checks of the independent height obstruction use the [two sets of supplementary files](SUPPORT.md).

### Reproducing the full span table

From this entry folder use Python 3.11 or later with assertions enabled. The last command checks the full table of Section 14 and takes longer than the default range.

~~~sh
python -B support/set-03/four.py
python -B support/set-03/recheck.py
python -B support/set-03/totally_real.py
python -B support/set-03/isolate.py 512
~~~

The two rational enumerations examine 745 and 9,560 triple-root candidates and 11,230 and 20,418 double-root candidates. The two totally real searches find the same extra polynomial. For span 512 each pattern gives 16,129 groups and 88,083,136 candidate shapes. The numbers of certified separators are 1,373,632 and 2,731,135, respectively. This tests the bounded window. The unbounded assertions rely on the analytic and arithmetic proofs.
