# Reproducing PC-MPRS-01-223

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

### Primary calculations

Run the supplied calculations on a temporary copy. The runner preserves the distributed files. The scripts include assertions and illustrative computations, whose coverage differs.

~~~sh
python -B run.py
~~~

- [code/scripts/check_bounds.py](code/scripts/check_bounds.py)

The calculation list is in [COMMANDS.json](COMMANDS.json). The runner stops at the first nonzero exit code. Some exhaustive checks may take several minutes.

### Additional results

Use Python 3.11 or later with assertions enabled in the entry directory.

~~~sh
python -B rechecks/majorant.py
python -B rechecks/primeblocks.py
~~~

The section numbers and appendix in these checks refer to the [companion paper](papers/support-01.pdf). The [rational certificate](rechecks/majorant.txt) checks the exponential of Euler's constant, integrates the two polynomial bounds in Section 7, reconstructs the quartic in Section 10 by exact interpolation and verifies the constants in the bound 0.565. The [prime-power tests](rechecks/primeblocks.txt) verify the arithmetic identities in the appendix for 120 combinations of cutoff and multiplicative function. Logarithms are handled by matching each coefficient separately. The finite tests do not establish the limiting arguments.

Additional test for endpoints using Python 3.11 or later with assertions enabled.

~~~sh
python -B rechecks/endpoints.py
~~~

The program enumerates all nonempty admissible families of disjoint open intervals on integer grids of denominators 2 through 18, including touching intervals. It computes sum constraints by recording the largest upper sum at each lower sum. All mass comparisons use rational products. A second test checks the shortened-interval example through m = 50. These experiments test finite geometric statements only. See the [output](rechecks/endpoints.txt).

#### The improved upper bound

Run `python -B rechecks/sharpen.py` from the entry directory with assertions enabled. Compare the [rational calculations](rechecks/sharpen.txt). The program checks the local cutoff, the three quadratic maxima, the convexity inequalities, the tangent comparisons at all four interpolation nodes and the area in Section 10A. These imply the upper bound 0.558 given the variational formula. The program for the preliminary bound 0.565 remains available for checking Sections 9 and 10.
