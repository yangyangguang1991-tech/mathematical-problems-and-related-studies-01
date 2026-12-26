# Reproducing PC-MPRS-01-010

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

### Reproducing the extension

[Exact checks](extension/verify010.py) · [Output](extension/expected.txt)

From the entry directory run the following commands.

~~~sh
cd extension
python -B crosscheck.py
python -m pip install -r requirements.txt
python -B verify010.py
python -B crosscheck.py --arb
~~~

Compare the output of the numbered program with `expected.txt`. The optional Arb output is in [crosscheck.txt](extension/crosscheck.txt). Build the paper by running `pdflatex -no-shell-escape Note.tex` twice from this directory with TeX Live. Start the following sections from the entry root.

### Primary calculations

Run the supplied calculations on a temporary copy. The runner preserves the distributed files. The scripts include assertions and illustrative computations, whose coverage differs.

~~~sh
python -B run.py
~~~

- [code/beatty/beatty.py](code/beatty/beatty.py)

The calculation list is in [COMMANDS.json](COMMANDS.json). The runner stops at the first nonzero exit code. Some exhaustive checks may take several minutes.

### Supplementary programs

See [the list of files and commands](SUPPORT.md) for a separate record of these calculations.

From the entry directory, use the following commands. The second includes all optional commands in [SUPPORT.json](SUPPORT.json). Each command runs in a temporary directory with a fresh copy of its own input files.

~~~sh
python -B run_support.py
python -B run_support.py --all
~~~

### Interpretation of the finite checks

The program *beatty.py* encloses $e^\gamma$ between adjacent multiples of $10^{-2100}$. It converts the interval to one for $1/(1+e^\gamma)$, then computes two neighboring fractions of determinant one. Their mediant has the smallest possible denominator in the open interval. This gives the bound in the field *guaranteed_through*. The continued-fraction calculation in *continued.py* uses a finer binary grid. Its output and the exponential-integral calculation below concern the same 10,700 decimal places.

The supplementary program *finite.py* tests 1,423 ordered coprime pairs with $1\le p,q\le48$. For $P=p+q$ it compares the two floor sequences with slopes $P/q$ and $P/p$ through $2P$. It checks both gaps, both repetitions and all prefix counts. Replacing the second floor by $\lceil jP/p\rceil-1$ removes both defects in each period. The total number of positive positions tested over all pairs is 137,776.

Two rational Euler–Maclaurin calculations with $(n,m)=(100,16)$ and $(128,15)$ enclose $e^\gamma$ in the same interval of length $10^{-45}$. The endpoints determine each of the first 100 terms of each sequence and show that each integer from 1 through 100 occurs once. The longer coverage bound in the extension uses the proof and certificate in that directory. None of these finite calculations tests irrationality.

### Additional results

The exponential-integral method in Section 3 uses only Python 3.11 or later and the standard library. Run this command from the entry directory.

~~~sh
python -B rechecks/integral.py
~~~

Compare the output with [the certificate](rechecks/integral.txt). The large integers are hexadecimal. The first line identifies the common floor after scaling by 10^10700. Compare its digest with the field floor_hex_sha256 in [the independent Euler–Maclaurin calculation](support/set-01/continued.json). All computations use integers. The script performs 262144 backward steps followed by a continued-fraction search and can take several minutes. The final rational comparisons and determinant check can also be verified on their own.


### Interpreting the digests

The programs generate the values locally. For a separate comparison with the public sequences, take the first 61 terms of [A093609](https://oeis.org/A093609/b093609.txt), 69 of [A093610](https://oeis.org/A093610/b093610.txt), 2,000 digits of [A073004](https://oeis.org/A073004/b073004.txt), 10,000 digits of [A261178](https://oeis.org/A261178/b261178.txt) and 10,000 terms of [A094644](https://oeis.org/A094644/b094644.txt). For the digit lists include the leading 1. For each list join the decimal representations of the values with a single comma and no spaces, indices or final newline. Compare the SHA-256 digest of that ASCII string with the corresponding csv_sha256 value. The table for A094644 starts at index 0. The others start at 1. All five digests agreed with the indicated public prefixes. These computations generate the values without network access. The comparison with OEIS is optional.
