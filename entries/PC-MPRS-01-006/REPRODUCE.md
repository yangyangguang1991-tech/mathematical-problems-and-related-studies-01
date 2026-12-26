# Reproducing PC-MPRS-01-006

[Entry](README.md) · [Sources](REFERENCES.md)

## Requirements

Use a fresh copy of this entry, with Python 3.11 or newer and assertions enabled. Start each group of commands in the entry directory unless a different location is specified. Use the published package versions where specified. For the rational projection, each family can be run separately by appending its group number from 1 to 5 to the command for `rechecks/rational.py`. The second and fourth families each require more than five million resultants.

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

### Reproducing the extension

[Exact checks](extension/verify006.py) · [Output](extension/expected.txt)

From the entry directory run the following commands.

~~~sh
cd extension
python -B verify006.py
~~~

Compare the output of the numbered program with `expected.txt`. Build the paper by running `pdflatex -no-shell-escape Note.tex` twice from this directory with TeX Live. Start the following sections from the entry root.

### Supplementary programs

See [the list of files and commands](SUPPORT.md) for a separate record of these calculations.

From the entry directory, use the following commands. The second includes all optional commands in [SUPPORT.json](SUPPORT.json). Each command runs in a temporary directory with a fresh copy of its own input files.

~~~sh
python -B run_support.py
python -B run_support.py --all
~~~

Additional requirements include python-flint==0.8.0.

### Certificate checks

The [certificate checker](appendix/check.py) verifies witnesses and recorded totals. The [PowerShell runner](appendix/enumerate.ps1) compiles the local C# sources for the three optional enumerations. The flats calculation compares the row-space output. The interval calculation checks smooth sets, rank-two diameters and restricted searches. The widths calculation compares node counts for one complete range and two restricted ranges. The finite searches do not prove that their reductions exhaust the mathematical cases.

Use Python 3.11 or newer with assertions enabled. Install PowerShell 7 with the pwsh executable on the search path for the last three commands. Each enumeration works in a temporary directory. The two interval searches can take many minutes.

~~~sh
cd appendix
python -B check.py
python -B check.py flats
python -B check.py interval
python -B check.py widths
~~~

### Additional results

Run the following from the entry directory with Python 3.11 or later. Use assertions throughout.

~~~sh
python -B rechecks/models.py
~~~

[Expected results](rechecks/models.txt) include sign orbits with the fixed assignments counted separately, the unpruned kernel count from injections of quotients, exponent sets of least span, the ranks of product relation matrices and the rational examples. This program uses only the standard library.

The exhaustive rational parameter calculation requires python-flint 0.8.0. It runs all five classes, with an optional argument from 1 to 5 for just one class. Each result is compared with the supplied numerical record. This is a long calculation.

~~~sh
python -B rechecks/rational.py
~~~

PowerShell 7 with .NET 8 or later is needed for the diameter calculations. Run this loop from PowerShell in the entry directory. Compare the output line by line with [the exact counts](rechecks/diameters.txt). The loop uses fixed endpoints for each diameter. The two earlier commands in the certificate section for intervals and widths cover the base range through 55.

~~~powershell
foreach ($w in 56..69) {
    pwsh -NoProfile -NonInteractive -File rechecks/diameter.ps1 $w
    if ($LASTEXITCODE -ne 0) { throw "Diameter $w failed" }
}
~~~

Use the [real-parameter verifier](models/verify.py) for the model calculations. The first command verifies the stored model certificates, evaluates the trace forms and compares the one-dimensional calculations. The second checks irreducibility of the defining polynomials for all eight maximizing pairs, the positive embeddings and the four set sizes. Compare its [output](rechecks/algebraic.txt). The third command recomputes all five projections and fibers with python-flint 0.8.0. For a single family add --group followed by its number. A full run may take hours.

~~~sh
python -B models/verify.py
python -B rechecks/algebraic.py
python -B models/verify.py --full
~~~

The projection is shared between the stored intersection certificates and the evaluations in their number fields. Only a full run tests regeneration of the list of possible intersections.

### Diameter bound

The finite calculation in [Sections 7–10](extension/Note.pdf) uses [the search code](extension/layers.cs) and [the PowerShell runner](extension/layers.ps1). Use PowerShell 7.5 or later. Start from a fresh entry directory without an output file of the same name. The program uses exact integer arithmetic. It first compares the recursive search with direct enumeration on 48 small tables. It then searches every width in the selected range.

~~~powershell
pwsh -NoProfile -NonInteractive -File extension/layers.ps1 -From 1 -Through 100
~~~

The file `layers-1-100.txt` contains one line per width. Compare all six fields with the [width table](extension/Widths.md), ignoring thousands separators. For a shorter run, choose a contiguous range between 1 and 100. This changes the output filename. Subranges may be concatenated in increasing order without adjusting the counts. The program stops on a witness or an exceeded capacity. Check that the last requested width was printed. Widths near the upper end can take considerably longer than the initial widths.

The [second enumeration](extension/widths.ps1) covers an overlapping range by a different method. Its output counts are cumulative, as specified in the second table.

~~~powershell
pwsh -NoProfile -NonInteractive -File extension/widths.ps1 -From 70 -Through 72
~~~
