# Sources and related results

[Entry](README.md) · [Reproduction](REPRODUCE.md)

## Source list

1. [OEIS Foundation. The On-Line Encyclopedia of Integer Sequences. A090801 · Internal format](https://oeis.org/A090801/internal)

## Use of prior work

### Attribution for the two questions

The comments of Dean Hickerson, Paul Curtz and Thomas Ordowski are in [A090801](https://oeis.org/A090801/internal) and its [revision history](https://oeis.org/history?seq=A090801). See [Pomerance and Wagstaff, Proposition 1](https://math.dartmouth.edu/~carlp/pw2.pdf) for the least positive even index and [A074777](https://oeis.org/A074777) for the distinct divisor-sum problem. The [Cunningham tables](https://homes.cerias.purdue.edu/~ssw/cun/pmain1126a.txt) and [transcription](https://github.com/postvakje/Reformatted-Cunningham-Project-tables) supplied candidate values in the initial set. No table is required when checking the certificate.

### Primitive parts of the cyclotomic factor

At index 2d the definitions in [A250197](https://oeis.org/A250197/internal) and [A250198](https://oeis.org/A250198/internal) give the two gcds in Proposition 5. Their prime-index lists are not used. The restrictions on the least even index supply the lower bounds for the number of prime factors.

### Sources on prime successors

- [Pomerance and Wagstaff, Proposition 1](https://math.dartmouth.edu/~carlp/pw2.pdf#page=2) gives the inverse on the least even indices. [Theorem 3](https://math.dartmouth.edu/~carlp/pw2.pdf#page=11) supplies a lower bound for the number of distinct denominators. [Section 5.2 and Table 8](https://math.dartmouth.edu/~carlp/pw2.pdf#page=13) give the proposed image estimate, density question and numerical comparison.
- [Luca and Pomerance, Theorem 1.3](https://math.dartmouth.edu/~carlp/rangeoflambda13.pdf#page=3) concerns the unrestricted image. For weighted sieve estimates see [Pollack, Theorem 1.1](https://www.pollack-math.net/brunmultiplicative4.pdf#page=2) and [the author's corrections](https://www.pollack-math.net/errata-nonnegative.pdf). The finite sieve in the article is proved directly.
- The constant comes from [Mertens' product formula](https://blogs.ethz.ch/kowalski/2009/04/25/the-mertens-formula/). The uniformity used in the prime sum is the case A = 1 of the [Siegel–Walfisz theorem](https://mathworld.wolfram.com/Siegel-WalfiszTheorem.html), also in Montgomery and Vaughan, *Multiplicative Number Theory I*, Corollary 11.21.
- For the separate difference quotient see [A090801](https://oeis.org/A090801/internal) and [its history](https://oeis.org/history?seq=A090801&start=20).

### Candidate primes for the valuation bounds

The additional 32 pairs use numerical leads from [FactorDB](https://factordb.com/) for the three families 2^ell - 1, 2^ell + 1 and 2^(2 ell) + 1. For example, the [entry for 2^1559 + 1](https://factordb.com/index.php?query=2%5E1559%2B1) supplies a candidate for ell = 1559. The [local certificate](rechecks/denominators.py) establishes the required primality and congruences independently. Completeness of the database is immaterial.

## Within the volume

Links to other entries use the v1.0.0 tag. See the [local texts](README.md) for this entry.

- [PC-MPRS-01-087](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-087) · Proposition 4.4 of He and Shiue and power sums of Orr · Related study
- [PC-MPRS-01-091](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-091) · Successors of Bernoulli denominators in the Pomerance-Wagstaff problem · Related study
