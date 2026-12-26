# Reproducing PC-MPRS-01-221

[Entry](README.md) · [Sources](REFERENCES.md)

## Requirements

Use a current full TeX Live installation with pdfLaTeX. Work on a copy of the entry directory.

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

The arguments in this entry require no separate numerical program.
