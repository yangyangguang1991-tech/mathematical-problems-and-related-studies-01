# Reproducing PC-MPRS-01-007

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

See [the list of files and commands](SUPPORT.md) for a separate record of these calculations.

From the entry directory, use the following commands. The second includes all optional commands in [SUPPORT.json](SUPPORT.json). Each command runs in a temporary directory with a fresh copy of its own input files.

~~~sh
python -B run_support.py
python -B run_support.py --all
~~~

Additional requirements include Node.js with BigInt support.

### Additional results

Run these commands from the entry directory, with Python assertions enabled. The last two commands require PowerShell 7 with a C# compiler available through Add-Type, and Node.js with BigInt support. The interval scan and the extension-field enumeration take considerably longer than the small-prime checks.

~~~sh
python -B rechecks/countsmall.py
python -B rechecks/short.py
python -B rechecks/count23.py
python -B rechecks/products.py
pwsh -NoProfile -NonInteractive -File rechecks/enumerate.ps1
node support/set-01/examples.cjs
~~~

Compare [the small fields](rechecks/countsmall.txt), [the normalized subsets at 23](rechecks/count23.txt) and [direct product and sum coverage](rechecks/products.txt). The [C# output](rechecks/enumeration.txt) covers prime fields through 47 and the separate rational translation test at diameter at most 31. In that test the threshold is a product-minus-quotient margin of -14. The [extension-field output](rechecks/extensions.txt) comes from the full enumeration, without the quick option. These tests are finite. The classifications for unrestricted fields require the additional arguments in the papers.
