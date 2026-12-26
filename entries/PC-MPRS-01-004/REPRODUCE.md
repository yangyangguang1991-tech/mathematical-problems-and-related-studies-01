# Reproducing PC-MPRS-01-004

[Entry](README.md) · [Sources](REFERENCES.md)

## Requirements

Use a fresh copy of this entry, with Python 3.11 or newer and assertions enabled. Start each group of commands in the entry directory unless a different location is specified. Use the published package versions where specified.

## Typesetting

Run the following commands with pdfLaTeX from a full TeX Live installation. Start in the entry directory.

~~~sh
cd papers
pdflatex -no-shell-escape -halt-on-error manuscript.tex
pdflatex -no-shell-escape -halt-on-error manuscript.tex
pdflatex -no-shell-escape -halt-on-error related-003.tex
pdflatex -no-shell-escape -halt-on-error related-003.tex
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

### Companion programs

The checks below accompany the enclosed arguments. Run each command from the entry directory in a fresh copy, using Python 3.11 or later with assertions enabled. 

[verify_patterns.py](additional/003/verify_patterns.py)

~~~sh
cd additional/003
python -X utf8 -B verify_patterns.py
~~~

[verify_thirteen.py](additional/003/verify_thirteen.py)

~~~sh
cd additional/003
python -X utf8 -B verify_thirteen.py
~~~

### Additional results

From the entry directory, use Python 3.11 or later with assertions enabled. The first six programs are independent checks of individual claims. The last three verify the 381-digit example, compute exact power thresholds on supplied candidates, and recover the 355-digit example respectively.

~~~sh
python -B rechecks/examples.py
python -B rechecks/normal_forms.py
python -B rechecks/extremal.py
python -B rechecks/isolated.py
python -B rechecks/mishutka.py
python -B rechecks/split.py
python -B support/set-01/verify_exact_three.py
python -B support/set-01/verify_power_candidates.py
python -B rechecks/allocation.py 18
~~~

The allocation search uses floating-point logarithms to find a witness and may depend on rounding. The [exact certificate](rechecks/isolated.py) checks the printed integer independently using only primes through 853. Compare [the allocation](support/set-01/short_three.json), [the endpoint bounds](rechecks/isolated.txt), [the layer counts](rechecks/extremal.txt), [the ordinary four-term example](rechecks/mishutka.txt), and [the 372-digit alternative](rechecks/split.txt).

#### Full product and gap searches

The first command includes a test of the residue filter. The second must keep the gap fixed to obtain the complete list of six pairs. These computations can take several minutes or longer.

~~~sh
python -B rechecks/centers.py --test
python -B rechecks/centers.py --bound 20000000000000000000000 --frontier
~~~

Compare the complete JSON objects with [the minimum at the smaller bound](rechecks/gap.json) and [the six-pair list at twice the bound](rechecks/frontier.json).

#### Full support searches

The argument 1000 in the default supplementary run is a startup test. It visits only one node. To check the stated bounds with the separate C# implementation use PowerShell 7.4 or later with .NET 8 or later and Add-Type. The compiler checks for arithmetic overflow. Run the following commands in separate processes.

~~~sh
pwsh -NoProfile -NonInteractive -File rechecks/product.ps1 24 2
pwsh -NoProfile -NonInteractive -File rechecks/product.ps1 24 4
pwsh -NoProfile -NonInteractive -File rechecks/radical.ps1 25 2
~~~

Compare [gap two](rechecks/product-2.txt) and [gap four](rechecks/product-4.txt). A line below the counts would be an unresolved product. In [the power search](rechecks/radical-25-2.txt) there are eight such lines. Their order and all counts agree with [the full input](rechecks/full.json) used in the threshold check. The independent subset-sum implementations use the same mathematical criterion.

For the corresponding Python searches, run the following from the entry directory. Large inputs can take substantially longer than the compiled runs. The Python routine tests the two Euler ratios separately. Only the compiled product routine checks the stronger product inequality at the two smaller bounds. Ignore the trailing elapsed time when comparing output.

~~~sh
python -B support/set-01/verify_powers.py 1000000000000000000000000
python -B support/set-01/verify_powers.py 1000000000000000000000000 --gap 4
python -B support/set-01/verify_powers.py 10000000000000000000000000
~~~

A successful run on the saved candidates alone does not establish that the list is exhaustive.

The Python runs through 10^24 reproduce [the gap-two list](rechecks/two.json) and [the gap-four list](rechecks/four.json). These records test the two Euler factors separately.
