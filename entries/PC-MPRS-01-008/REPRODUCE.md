# Reproducing PC-MPRS-01-008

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

Run these commands in the entry folder. The first two require Python 3.11 or later with assertions enabled. The last two use 64-bit PowerShell 7.4 or later with a .NET compiler available to Add-Type. Allow several gigabytes of free memory and run the two large enumerations separately. The programs use at most eight worker threads. No external data are needed.

~~~sh
python -B rechecks/odd_powers.py
python -B rechecks/sp_tail.py
pwsh -NoProfile -NonInteractive -File rechecks/adjacent.ps1
pwsh -NoProfile -NonInteractive -File rechecks/neighbors.ps1
~~~

Compare [the valuation test](rechecks/odd_powers.txt), [the rational bounds](rechecks/sp_tail.txt), [the prime bitset enumeration](rechecks/adjacent37.txt) and [the segmented enumeration](rechecks/neighbors.txt). The first script must match the first square-prime checkpoint below 2^25. The two large enumerations must give exactly the same pair count and scaled sum at 2^37. Each reciprocal is multiplied by 10^17 and rounded down separately. For the upper bound add twice the pair count before dividing by the scale. The ordinary twin-prime lower bound is also printed by the bitset enumeration. The proof of the infinite tail uses Sections 3 and 4 as well as the rational checks.
