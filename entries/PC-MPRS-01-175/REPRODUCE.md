# Reproducing PC-MPRS-01-175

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

Additional requirements include numpy and gmpy2.

The runner uses only one example modulus for the sieve. The full comparison has its own command in [the supplement](SUPPORT.md).

### Additional results

In a fresh extraction, keep Python assertions enabled. The table comparison needs only the standard library. Install NumPy and gmpy2 for the larger sieves. From the entry directory run the following commands.

~~~sh
python -B rechecks/tables.py
python -B rechecks/slices.py
python -B support/set-01/base.py
python -B support/set-01/independent.py 4
python -B support/set-01/independent.py 60 9 25
python -B support/set-01/independent.py 7
python -B support/set-01/mx150_triangle.py
python -B support/set-01/full.py
~~~

Compare the [table output](rechecks/tables.txt) with the transcription, endpoint inequalities and enumeration through m equal to 48 and d equal to 110. The [additional sieve output](rechecks/slices.txt) lists the prime and the final period multipliers for the diagonal and each of the four fixed middle coordinates. Every final set is empty. The five columns cover 119,508,682 stage inputs altogether. The base calculation checks the lower region through m equal to 255. Each argument of the independent sieve must leave zero unresolved triples. Its timing fields can vary. The triangular calculation ends with no residual classes. The last command is the longest one. It recomputes all 5,131,034,105 stage inputs and compares every stage with the stored certificate. The count includes repeated inputs at different stages. Inspecting the recorded schedule alone does not repeat the lifts.

### Testing the four-term identity

Run `python -B rechecks/four_terms.py` with Python 3.11 or later and assertions enabled. The standard library suffices. Compare [the exact output](rechecks/four_terms.txt). It checks the grouping identity through total degree 24 and tests all 589,760 triples with $1\le m<a\le96$ and $1\le\ell\le2a$. These tests include values of ell larger than a. They do not replace the argument about arbitrary polynomial degree or the proof of finiteness.
