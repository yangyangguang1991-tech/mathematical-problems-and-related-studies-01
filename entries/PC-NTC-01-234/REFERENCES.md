# Sources and related results

[Entry](README.md) · [Reproduction](REPRODUCE.md)

## Source list

1. [OEIS Foundation. The On-Line Encyclopedia of Integer Sequences. A397607 · Internal format](https://oeis.org/A397607/internal)

## Use of prior work

### Sources for the argument

[Pomerance and Wagstaff](https://math.dartmouth.edu/~carlp/pw2.pdf#page=10), Lemma 3 for the denominator test at primes at least five, Theorem 3 for positive density, Theorem 4 for zero density and Theorem 5 for conditional lower bounds. [Maynard, Theorem 3.5](https://arxiv.org/pdf/1405.2593#page=4) applies to the trivial field extension. [Kellner and Sondow](https://math.colgate.edu/~integers/s95/s95.pdf#page=7) give the denominator formulas. See also [A092307](https://oeis.org/A092307), [A397607](https://oeis.org/A397607), the [SeqFan discussion](https://groups.google.com/g/seqfan/c/pXLwQ3SCo1k) and [Eldar's table](https://oeis.org/A397607/b397607.txt).

[Luschny](http://www.luschny.de/math/zeta/VonStaudtPrimes.html) asks whether the ratio of the two prime counts converges. [Lebed’s program](https://www.antonlebed.com/code/dvalue.py) uses the exclusion of prime divisors $s$ of $(p-1)/2$ for which $2s+1$ is prime. The finite graph calculation in the paper also uses composite divisors. The accompanying programs perform the calculation independently.

### Predecessors with two prime factors

The [OEIS proof collection, A397607](https://github.com/globalskymail-ctrl/oeis-proofs/blob/c5025140733ca36e212b3c96382cee39eda329e1/proofs/A390000-A399999/A397607.pdf) records the least common multiple criterion and characterizes the case where the predecessor has two distinct prime factors. It also gives the witnesses five and seven for thirteen. The chain argument here uses arbitrary selected pairs from an admissible system of prime-producing forms.
