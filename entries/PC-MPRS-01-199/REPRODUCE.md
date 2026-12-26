# Reproducing PC-MPRS-01-199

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

Run the [finite tests](SUPPORT.md) in temporary copies with the included runner.

~~~sh
python -B run_support.py
~~~

### Additional results

Run from the entry directory with Python 3.11 or later, with assertions enabled. Install NumPy in the Python environment for the histogram. The local comparison needs only the standard library.

~~~sh
python -B rechecks/local_ratios.py
python -B rechecks/density_certificate.py
~~~

Compare the console output with [the local checks](rechecks/local_ratios.txt) and [the exact probability bounds](rechecks/density_certificate.txt). The last command can take several minutes. The values under lower_bound_exact and upper_bound_exact are rational. The decimal array reports outward rounding to eight places. This run used NumPy 2.3.5. Independent lower and upper histograms lose mass when integer counts are rounded down. The proof charges all losses in the adverse direction. Changing the cutoff, width or mesh changes the certificate.

### Calculations for the density bound

The finite coordinate-sum program tests the higher-dimensional formulas discussed in [entry 197](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-197). It plays no role in the density enclosure. For the two-coordinate calculations use [the local comparison](rechecks/local_ratios.py) and [the density certificate](rechecks/density_certificate.py).
