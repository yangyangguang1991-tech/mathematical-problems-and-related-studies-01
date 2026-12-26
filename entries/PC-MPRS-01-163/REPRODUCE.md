# Reproducing PC-MPRS-01-163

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

The default triangle calculation covers the smaller heights. For the separate height-six calculation use <code>node tri_more.js --six</code> in its set directory.

### Additional results

The following commands test the arithmetic boundary and sparse construction, the quaternary supplement and the last ternary delay. Use Python 3.11 or later without optimization and Node.js 20 or later. The seed computation can take several minutes.

~~~sh
python -B rechecks/sparse_paths.py
python -B rechecks/cold4.py
python -B rechecks/seed4b.py
node support/set-02/tri_more.js --six
~~~

Compare the [finite arithmetic and sparse tests](rechecks/sparse_paths.txt), [tuple enumeration](rechecks/cold4.txt), [byte enumeration](rechecks/seed4b.txt) and [height-six transcript](rechecks/six163.txt). The tuple calculation repeats the first eight rows of the byte calculation using explicit sets. The byte calculation checks all 121 normalized shapes up to width 80. The sparse tests check finite identities, including the special replacement for consecutive bases. They cannot establish the asymptotic conclusion. The ternary argument corresponding to the ternary scripts is in Sections 13 to 18 of the expanding-branch paper.

The repeated-correction paper also requires the following separate computations, in the entry directory. Use 64-bit Node.js 20 or later with ample memory. Run one process at a time. The large residue tables can take several minutes. Do not move the data files [lifts.json](rechecks/lifts.json) and [families.jsonl](rechecks/families.jsonl) away from the scripts.

~~~sh
node rechecks/blocks.js
node rechecks/lifts.js
node rechecks/coefficients.js
node rechecks/coefficients.js --delta
node rechecks/short.js
~~~

Compare the full standard output, in order, with the [block bounds](rechecks/blocks.txt), [higher lifts](rechecks/lifts.txt), [coefficient tests](rechecks/coefficients.txt), [delay tests](rechecks/delays.txt) and [short rounds](rechecks/short.txt). Exit status must be zero. In the short test, b and r in the checks rows are the bound and ratio in thousandths. Each trace ends at zero. For an independent repeat of the four correction layers at length 16 and count five, use PowerShell 7 with Add-Type and compare [the resulting counts and all missing classes](rechecks/k163a.txt).

~~~sh
pwsh -NoProfile -NonInteractive -File rechecks/k163a.ps1
~~~
