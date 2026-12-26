# Reproducing PC-MPRS-01-011

[Entry](README.md) · [Sources](REFERENCES.md)

## Requirements

Use a fresh copy of this entry, with Python 3.11 or newer and assertions enabled. Start each group of commands in the entry directory unless a different location is specified. Use the published package versions where specified. For the rational projection, each family can be run separately by appending its group number from 1 to 5 to the command for `rechecks/rational.py`. The second and fourth families each require more than five million resultants.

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
