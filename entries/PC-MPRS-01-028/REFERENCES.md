# Sources and related results

[Entry](README.md) · [Reproduction](REPRODUCE.md)

## Source list

1. [OEIS Foundation. The On-Line Encyclopedia of Integer Sequences. A294912](https://oeis.org/A294912)
2. [OEIS Foundation. The On-Line Encyclopedia of Integer Sequences. A007520](https://oeis.org/A007520)
3. [OEIS Foundation. The On-Line Encyclopedia of Integer Sequences. A244628](https://oeis.org/A244628)
4. [OEIS Foundation. The On-Line Encyclopedia of Integer Sequences. A376255](https://oeis.org/A376255)
5. [OEIS Foundation. The On-Line Encyclopedia of Integer Sequences. A376255 · Table of indexed values](https://oeis.org/A376255/b376255.txt)
6. [Jonas Kaiser (2016). On the relationship between the Collatz conjecture and Mersenne prime numbers. arXiv:1608.00862 · PDF p. 28](https://arxiv.org/pdf/1608.00862#page=28)
7. [C. Pomerance, J. L. Selfridge and S. S. Wagstaff, Jr. The pseudoprimes to 25 · 10⁹. Mathematics of Computation 35 (1980), 1003–1026 · PDF p. 7](https://math.dartmouth.edu/~carlp/PDF/paper25.pdf#page=7)
8. [Daniel Larsen (2025). Carmichael Numbers in All Possible Arithmetic Progressions. arXiv:2504.09056v2 · PDF p. 6](https://arxiv.org/pdf/2504.09056v2#page=6)

## Use of prior work

### The sign condition and the sequence comments

[Pomerance, Selfridge and Wagstaff, Theorem 3, p. 1009](https://math.dartmouth.edu/~carlp/PDF/paper25.pdf#page=7) prove the strong to Euler–Jacobi implication. Their [p. 1018](https://math.dartmouth.edu/~carlp/PDF/paper25.pdf#page=16) gives 5455590801. [Gupta’s table](https://oeis.org/A376255/b376255.txt) begins with the three strong multiples of three through one trillion. Compare [A175865](https://oeis.org/A175865), [A244626](https://oeis.org/A244626), [A244628](https://oeis.org/A244628), [A294912](https://oeis.org/A294912) and [A007520](https://oeis.org/A007520). The comment equating two composite sets and the separate suggestion to multiply the divisor by three have different truth values.

### Parameter conventions and counting inputs

[Underwood’s profile](https://t5k.org/bios/page.php?id=181) gives the gcd and sign requirements in the section on the quadratic with constant term minus y. [Baillie, Fiori and Wagstaff, p. 19](https://arxiv.org/pdf/2006.14425#page=19) already describe infinitude with residue three modulo eight. For the count using a fixed divisor see [Larsen, Proposition 1](https://arxiv.org/pdf/2504.09056v2#page=6). The stronger bound uses the two appendices of [the exponent paper](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-031), included locally. They state the external [prime character estimate](https://github.com/JENW1N/erdos1057-lean/blob/fd7bc2cac0e0518406be9eb6f07b29cb5239b0e3/standalone/Challenge.lean#L354508) and the use of [Hughes, Theorems 3 and 5](https://arxiv.org/pdf/2612.15815v1#page=2).

## Within the volume

Links to other entries use the v1.0.0 tag. See the [local texts](README.md) for this entry.

- [PC-MPRS-01-031](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-031) · Exponent counts on the negative branch and prescribed common divisors · Cited in the local documents
- [PC-MPRS-01-041](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-041) · Residue classes and the composite terms of A175865 · Cited in the local documents
- [PC-MPRS-01-019](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-019) · Carmichael counts with a growing smoothness parameter
- [PC-MPRS-01-022](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-022) · Compatible products of an exact number of primes
- [PC-MPRS-01-032](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-032) · Feasible prime factor counts in each unit class
- [PC-MPRS-01-046](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-046) · The least composite omitted by the extra condition on A294912
