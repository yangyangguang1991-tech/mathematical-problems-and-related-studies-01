# Reproducing PC-MPRS-01-200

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

Run the [finite tests](SUPPORT.md) in temporary copies with the included runner.

~~~sh
python -B run_support.py
~~~

### Additional results

Run in the entry directory with Python 3.11 or newer and assertions enabled.

~~~sh
python -B rechecks/boundary.py
python -B rechecks/saddle.py
~~~

The [exact boundary checks](rechecks/boundary.txt) cover the roots-of-unity identity, ordered tuples grouped by gcd and progression averages. The [partition calculation](support/case-01/verify_partitions.py) also compares the first 50 terms of A398920. No asymptotic estimate depends on the finite comparisons.

The [saddle enclosures](rechecks/saddle.txt) use rational interval arithmetic. At slope two let u be the exponential of minus the saddle and put B = 1/u - u. The integral is Li2(u) - Li2(-B), by integration of the logarithm series. The code brackets the derivative by monotonicity in minus log u and evaluates the two series with a geometric tail. The bounds for pi use Machin's formula. Run [the threshold tests](support/case-02/verify_thresholds.py) through the support runner to check the finite counts and the subcritical generating function.
