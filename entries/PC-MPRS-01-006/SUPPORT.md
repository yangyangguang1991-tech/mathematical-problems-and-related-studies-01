# Supplementary calculations

[Entry](README.md) · [Reproduction](REPRODUCE.md)

## Set 01

- [rational_models.py](support/set-01/rational_models.py)
- [smooth288.json](support/set-01/smooth288.json)

In a clean copy of this entry, the following commands apply to this set.

~~~sh
cd support/set-01
python -X utf8 -B rational_models.py
~~~

## Certificate checks

The [certificate checker](appendix/check.py) verifies witnesses and recorded totals. The [PowerShell runner](appendix/enumerate.ps1) compiles the local C# sources for the three optional enumerations. The flats calculation compares the row-space output. The interval calculation checks smooth sets, rank-two diameters and restricted searches. The widths calculation compares node counts for one complete range and two restricted ranges. The finite searches do not prove that their reductions exhaust the mathematical cases.

Use Python 3.11 or newer with assertions enabled. Install PowerShell 7 with the pwsh executable on the search path for the last three commands. Each enumeration works in a temporary directory. The two interval searches can take many minutes.

~~~sh
cd appendix
python -B check.py
python -B check.py flats
python -B check.py interval
python -B check.py widths
~~~
