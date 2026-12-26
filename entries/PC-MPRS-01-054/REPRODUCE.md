# Reproducing PC-MPRS-01-054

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

Run the following commands with Python 3.11 or later and assertions enabled from this directory.

~~~sh
python -B rechecks/mixed_packing.py
python -B rechecks/checkpairs.py
python -B rechecks/endpoint.py
~~~

The first program verifies the [periodic placements](rechecks/placements.dat) and the exact list of exceptions in the paper. The first four columns give the two pairs of offsets. The fifth is the period. Later columns give residue starts, adding one period to indicate the second shape. Compare the [ordered counts](rechecks/mixed_packing.txt). The second program recomputes the required cases without ordering the two shapes and uses an independent residue tally. Compare the [unordered counts](rechecks/checkpairs.txt). The last checks the example in the quadratic field and 16 scales in both orientations, with [output](rechecks/endpoint.txt).

The placements can be regenerated from scratch, which takes longer. Capture the output as a new file outside the entry directory. Use a shell with plain-text output and compare logical lines, allowing for line endings. The verifier needs no search.

~~~sh
python -B rechecks/mixed_packing.py --generate
~~~

The generator allows periods through 57. The largest period among the 26,410 supplied witnesses is 53. The independent checker enforces the latter bound. Success is certified by each placement. No nonexistence inference is made from running out of search nodes. The four excluded pairs use separate algebraic arguments.
