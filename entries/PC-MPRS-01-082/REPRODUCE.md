# Reproducing PC-MPRS-01-082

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
python -B rechecks/modes.py
~~~

Compare [modes.txt](rechecks/modes.txt). The program enumerates the joint law up to the prime 19, checks the aggregate inequality for every comparable pair at that cutoff, and computes the Table 6 counts by direct multiplication up to one million. The test of the final fraction uses integer comparisons. The full table is also supplied as an [archived output](rechecks/table6.txt) with its [C# program](rechecks/TableSix.cs). Use a separate working copy for the optional full check. With Mono, run

~~~sh
mcs -optimize+ -out:TableSix.exe rechecks/TableSix.cs
mono TableSix.exe
~~~

The sieve marks strict multiples of d with 2d+1 prime for d at least six. A skipped d is already marked and all its strict multiples inherit that mark. The three remaining possible tests for additional factors five, seven and eleven use d equal to two, three and five. The strict cutoff omits the sampled prime.
