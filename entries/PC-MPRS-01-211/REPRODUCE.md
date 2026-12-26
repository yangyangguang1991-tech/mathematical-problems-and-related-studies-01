# Reproducing PC-MPRS-01-211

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

### Primary calculations

Run the supplied calculations on a temporary copy. The runner preserves the distributed files. The scripts include assertions and illustrative computations, whose coverage differs.

~~~sh
python -B run.py
~~~

- [code/verify_nested_cycles.py](code/verify_nested_cycles.py)

The calculation list is in [COMMANDS.json](COMMANDS.json). The runner stops at the first nonzero exit code. Some exhaustive checks may take several minutes.

### Additional results

From this directory run Python 3.11 or later with assertions enabled.

~~~sh
python -B rechecks/cycles.py
~~~

Compare the [output](rechecks/cycles.txt). Through size 36 the program computes the coefficients from the logarithmic derivative and compares the unmarked counts and the first two factorial moments against a direct expansion by component count, using rational arithmetic. The final three lines use floating point and compare the log coefficient and the first two cumulants with their asymptotic predictions. The smaller [labelled recurrence](code/verify_nested_cycles.py) checks all 66 values of OEIS A392471 in rows 0 through 10, including column $k=0$, and the 22 row sums of OEIS A308338 from index 0 through 21.
