# Reproducing PC-MPRS-01-237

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

### Primary calculations

Run the supplied calculations on a temporary copy. The runner preserves the distributed files. The scripts include assertions and illustrative computations, whose coverage differs.

~~~sh
python -B run.py
~~~

- [code/hildebrand_weight/continued.py](code/hildebrand_weight/continued.py)
- [code/hildebrand_weight/finite.py](code/hildebrand_weight/finite.py)

The calculation list is in [COMMANDS.json](COMMANDS.json). The runner stops at the first nonzero exit code. Some exhaustive checks may take several minutes.

### Enclosing the constant

The two programs bound $e^\gamma$ by evaluating $\exp(\gamma+\log n)/n$. Write $H_n=\sum_{k=1}^n1/k$. The Euler–Maclaurin formula gives

$$
\left|\gamma+\log n-H_n+\frac1{2n}
-\sum_{j=1}^m\frac{B_{2j}}{2j n^{2j}}\right|
\le \frac{|B_{2m}|}{2m n^{2m}}.
$$

Indeed, apply the formula to $H_N-H_n$ and let $N$ tend to infinity. The bound follows by integrating $t^{-2m-1}$ over $[n,\infty)$ and using $|B_{2m}(\{t\})|\le |B_{2m}|$, which follows from the cosine series of the periodic Bernoulli polynomial. The tangent numbers $T_j=\tan^{(2j-1)}(0)$ satisfy
$B_{2j}/(2j)=(-1)^{j-1}T_j/(4^j(4^j-1))$. This identity follows by expanding $\tan z=\cot z-2\cot(2z)$ at zero.

The module *euler.py* takes $(n,m)=(20000,520)$ and uses a decimal grid with 2,120 places. After degree 1,450 it bounds the exponential tail by the first omitted term divided by $1-u/1452$, where $u$ is the upper argument. It returns endpoints one unit apart at the 2,100th decimal place.

The program *continued.py* takes $(n,m)=(2^{18},1800)$ and uses 36,200 fractional bits. It divides the argument by $2^{192}$, uses degree 210 with a tail bounded by twice the first omitted term, then squares the enclosure 192 times. All lower bounds are rounded down and all upper bounds up. The resulting interval lies strictly inside the decimal interval and its endpoints have identical floors after multiplication by $10^{10700}$. The two calculations share the tangent number recurrence.

### Finite multiplicative models

The program *finite.py* computes 45 decimal places separately with rational Bernoulli numbers. At $x=30$ it enumerates all 65,536 assignments of zeros and ones to the 16 prime powers up to 30, taking the value zero at higher powers. It compares the recursion with direct counts at every integer up to 30, verifies the large-prime decomposition and matches the coefficients of the individual logarithms. The extrema in the output refer only to this finite model. The 84 rational examples also include nonintegral cutoffs and nonzero values at higher powers.

### Additional results

From the entry directory, use Python 3.11 or later with assertions enabled.

~~~sh
python -B rechecks/primeblocks.py
~~~

The script uses exact rational local factors, computes the recursion for every integral argument up to the selected cutoff, and compares it with direct multiplicative evaluation. It also checks the large-prime removal identity and the coefficient of each logarithm in the harmonic kernel before evaluating logarithms. The prime number theorem, limiting estimates and extremal constructions require the written proofs. Compare the [recorded output](rechecks/primeblocks.txt).
