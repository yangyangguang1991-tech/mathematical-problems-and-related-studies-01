# Reproducing PC-MPRS-01-234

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

### Additional results

From the extracted entry directory use Python 3.11 or later with assertions enabled. The tests use the standard library.

~~~sh
python -B rechecks/chains.py
python -B rechecks/edges.py
python -B rechecks/ratios.py
~~~

Compare [chains.txt](rechecks/chains.txt), [edges.txt](rechecks/edges.txt), [ratios.txt](rechecks/ratios.txt). The checks cover the auxiliary congruences, graph, single exclusions, counts through ten million in the two ratio classes, a composite example, and propagation up to one million in A397607. Keep the scripts together. The graph program takes as input the upper numerator from the full conditional sieve. To recompute that numerator at the stated scale run both full commands below from the entry directory. The small Python example in SUPPORT.md alone gives no such bound.

~~~sh
python -B support/set-01/conditional.py 100000000 15
node support/set-01/bound_reverse.cjs 100000000 15
~~~

Compare the common fields in the [forward](rechecks/bound.json) and [reverse](rechecks/reverse.json) results, especially upper_scaled, which must be 10976456127349092114. The scale is ten to the twentieth power.

The full count tables use the archived outputs of two separate calculations. For a fresh divisor enumeration build [count.cpp](rechecks/count.cpp) with a C++17 compiler. A full run requires about 600 MB for the sieve arrays. Use a fresh working directory for output files, or run the following commands in a disposable copy of the entry.

~~~sh
c++ -O2 -std=c++17 rechecks/count.cpp -o count
./count all first_terms.txt
~~~

Compare [full_counts.txt](rechecks/full_counts.txt). The first column distinguishes rank among odd primes from a cutoff on prime values. The optional file gives the first 10000 terms. For a short run replace all with 4. For a separate propagation calculation use a 64-bit C# runtime with room for a two-gigabyte integer array. Save the [OEIS data](https://oeis.org/A397607/b397607.txt) as b397607.txt. The comparison requires exactly 10,000 data rows and a sieve limit of at least 257,611. For example, with Mono installed, run

~~~sh
mcs -optimize+ -out:StrictMultiples.exe rechecks/StrictMultiples.cs
mono StrictMultiples.exe 1000000000 result.json b397607.txt
~~~

Compare the counts and number of matched terms against the [propagation results](rechecks/strict_multiples_1e9.json), excluding elapsed time. The full archived calculations go beyond the default Python checks.
