# Reproducing PC-MPRS-01-127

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
