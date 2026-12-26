# Reproducing PC-MPRS-01-235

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

From the extracted entry directory use Python 3.11 or later with assertions enabled. The tests use the standard library.

~~~sh
python -B rechecks/svclasses.py
~~~

Compare [svclasses.txt](rechecks/svclasses.txt). The program evaluates the power sum modulo the fourth power of 103, checks the first numerator obstruction by Kummer reduction, verifies the small prime classes and constructs compatible units for all successful progression tests up to modulus 20 and index 100. It also checks 300 power sums. The default run needs no external data.

To add sequence comparisons, create a folder called tables. Download [A193267](https://oeis.org/A193267/b193267.txt), [A195989](https://oeis.org/A195989/b195989.txt), [A300330](https://oeis.org/A300330/b300330.txt), [A300711](https://oeis.org/A300711/b300711.txt) and [A069040](https://oeis.org/A069040/b069040.txt), using filenames A193267_b.txt and so on. The optional command expects complete tables of length 2000, 2000, 2000, 10000 and 10000 respectively. An extended source table must first be restricted to that many data rows. It adds an external field to the output.

~~~sh
python -B rechecks/svclasses.py tables
~~~
