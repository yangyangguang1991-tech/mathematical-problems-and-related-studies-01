# Reproducing PC-MPRS-01-188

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

### Additional results

Run from the entry directory with Python 3.11 or later and assertions enabled. All three programs use the standard library.

~~~sh
python -B rechecks/local_ratios.py
python -B rechecks/level_ranks.py
python -B rechecks/ties_constant.py
~~~

Compare [the definition tests](rechecks/local_ratios.txt), [the full ranking certificate](rechecks/level_ranks.txt) and [the interval calculation](rechecks/ties_constant.txt). The ranking program enumerates increasing prime lists and retains rational levels. All interval endpoints in the last program use integer arithmetic. Its budget test excludes binary exponents 8 through 40. The weighted product bounds the total contribution of all remaining exponents. Excluding every such individual case would require a different argument.
