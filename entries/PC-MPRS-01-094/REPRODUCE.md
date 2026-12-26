# Reproducing PC-MPRS-01-094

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
pdflatex -no-shell-escape -halt-on-error related-091.tex
pdflatex -no-shell-escape -halt-on-error related-091.tex
~~~

After the second pass, check that all cross-references resolve and that the fonts contain every symbol.

## Calculations

### Additional results

Run `python -B rechecks/denominators.py` with Python 3.11 or newer. It uses only the standard library. Assertions are mandatory. Compare with the [recorded output](rechecks/denominators.txt). The first four numbers count the initial odd primes, give their maximum, count the larger witnesses and count the primality records. The program then certifies two more witnesses by trial division, propagates the exclusions, checks the known denominators and rounds a density bound upwards. The program certifies sufficient obstructions. A failed witness search gives no evidence of membership.

The last four rows before the total separate the exact valuations 2 through 5. Their columns give the valuation, the number of excluded exponent primes, the number of excluded index primes, the least remaining odd prime, the lower bound on k and the density numerator with denominator 10^12. The 32 additional pairs and 34 supporting primality records are in the program. No download or database connection is needed.

For a second implementation with Node.js 20 or later, run the following command from the entry directory.

~~~sh
node rechecks/valuation.cjs
~~~

The [prime-first implementation](rechecks/valuation.cjs) reads the certificate literals in [denominators.py](rechecks/denominators.py) without executing Python. It generates a table of largest prime divisors, scans the possible witness primes and applies the valuation restrictions. Compare the four rows and the final numerator with the Python output. Each row rounds a single exact product upwards. The final numerator 24128898749 rounds the sum of the four exact products upwards only once, so it can be smaller than the sum of the displayed numerators.

#### Power sums on progressions

From the extracted entry directory use Python 3.11 or later with assertions enabled. The tests use the standard library.

~~~sh
python -B rechecks/progressions.py
python -B rechecks/verify_primes.py
~~~

Compare [progressions.txt](rechecks/progressions.txt), [verify_primes.txt](rechecks/verify_primes.txt). The first program uses exact finite differences and recurrences. The second uses [the small-prime data](rechecks/pratt.json) and [the 77 witness files](WITNESSES.md). Each file contains the exponent, length, positive starting term, proposed prime and proof. Each elliptic step contains a modulus, trace parameter, cofactor, curve coefficient and point. The checker reconstructs the constant coefficient from the point, verifies the complete chain and reports each start and bit length. Allow several minutes for this command.

#### Bernoulli denominators and their successors

With Python 3.11 or later and assertions enabled, run the following in this entry directory.

~~~sh
python -B rechecks/table8.py
python -B rechecks/table8.py --full
~~~

The [default calculation](rechecks/table8.txt) runs through one million. The full calculation reproduces all seven columns through one billion. Use a 64-bit interpreter with at least 1 GiB of available memory for this option. Compare the [first](rechecks/table8-full-1.txt) and [second](rechecks/table8-full-2.txt) full runs. Each run also checks all candidate denominators below 50,000 by a separate test.
