# Reproducing PC-MPRS-01-172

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

Additional requirements include Node.js with BigInt support.

### Additional results

Use Python 3.11 or later with assertions enabled, from this directory.

~~~sh
python -B rechecks/classes.py
python -B rechecks/shorttables.py
~~~

The [word checks](rechecks/classes.txt) use the expanded sum for each length-five word and iterate the recovered integer directly. They also check inverse steps and coding lengths for four prescribed endpoint examples and enumerate the four-letter digit set in Section 10 independently.

The [direct input checks](rechecks/shorttables.txt) cover 139,116 signed tables for moduli 3 through 14 in the negative drift range. No positivity filter is imposed. For obstruction index one they search ordinary integer starts for an adjacent word of at most five steps and replay the word on three representatives. The lengths refer to the first start found in input order. They also test the simultaneous zero-image branch and the exceptional alternating construction in Section 6. The separate breadth-first search in the supplement gives shortest lengths for its stated seven parameter pairs.
