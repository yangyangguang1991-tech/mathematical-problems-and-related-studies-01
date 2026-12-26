# Reproducing PC-MPRS-01-191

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

Work in the extracted entry folder. Use Python 3.11 or later, with assertions enabled, and Node.js 20 or later. For four prime factors run the Python check and the Node.js enumeration. The independent implementation uses 64-bit PowerShell 7 and Add-Type. Run the larger computations separately and allow at least two gigabytes of available memory. The label test establishes coverage and the JavaScript program enumerates divisors and tests ordinary representatives. The full set of calculations can take several minutes.

~~~sh
python -B rechecks/three.py
python -B rechecks/check_four.py
node rechecks/four.cjs
pwsh -NoProfile -NonInteractive -File rechecks/FourCompare.ps1
python -B rechecks/squarefull.py
python -B rechecks/cutoff.py
~~~

Compare [the three-prime list](rechecks/three.txt), [the four-prime cover](rechecks/check_four.txt), [the squarefull counts](rechecks/squarefull.txt) and [the explicit size estimate](rechecks/cutoff.txt). The programs check the supplied [three-prime cover](rechecks/cover.json), [four-prime cover](rechecks/tree43.json) and the stored results for [at most three primes](rechecks/verification.json) and [the squarefull sieve](rechecks/squarefull.json). No external input is needed.

Compare [the four-prime counts](rechecks/four.txt) and [the independent enumeration](rechecks/FourCompare.txt). The Node.js and C# programs share the certified list of traces. Both must give 6,994,301 distinct candidates and a single equality at 1,260. The original and reduced set sizes are 48 and 24. Each script resolves the paths to its inputs relative to the script itself.
