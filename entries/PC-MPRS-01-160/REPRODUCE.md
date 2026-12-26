# Reproducing PC-MPRS-01-160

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

From the entry directory, use Python 3.11 or later with assertions enabled.

~~~sh
python -B rechecks/fermat.py
python -B rechecks/offsets.py
~~~

The [full enumeration](rechecks/fermat.txt) includes the large representative first, then aggregates the smaller representatives after pruning. The time-window search visits more than 62 million depth-three prefixes for the smaller parameters alone. Allow several minutes. The weight search uses the penultimate pair only when four pairs remain possible. Its depth counts refer to nonterminal prefixes. All comparisons are exact integers. Each reported class is checked by ordinary integer iteration for all exponents 5 through 99, and the small layers are searched directly.

The [offset examples](rechecks/offsets.txt) check the single-pair constructions for three polynomial families, including an even offset. They check divisibility for imprimitive polynomials, a short range of excluded gaps for four other families, and the binomial bound used in the probability estimate.
