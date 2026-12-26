# Sources and related results

[Entry](README.md) · [Reproduction](REPRODUCE.md)

## Source list

1. [OEIS Foundation. The On-Line Encyclopedia of Integer Sequences. A376255](https://oeis.org/A376255)
2. [Daniel Larsen (2025). Carmichael Numbers in All Possible Arithmetic Progressions. arXiv:2504.09056v2 · PDF p. 6](https://arxiv.org/pdf/2504.09056v2#page=6)
3. [Daniel Larsen (2025). Carmichael Numbers in All Possible Arithmetic Progressions. arXiv:2504.09056v2 · PDF p. 50](https://arxiv.org/pdf/2504.09056v2#page=50)
4. [Robert Baillie, Andrew Fiori and Samuel S. Wagstaff Jr. (2020). Strengthening the Baillie-PSW primality test. arXiv:2006.14425 · PDF p. 19](https://arxiv.org/pdf/2006.14425#page=19)
5. [C. Pomerance, J. L. Selfridge and S. S. Wagstaff, Jr. The pseudoprimes to 25 · 10⁹. Mathematics of Computation 35 (1980), 1003–1026 · PDF p. 17](https://cr.yp.to/bib/1980/pomerance-pseudo.pdf#page=17)
6. [OEIS Foundation. The On-Line Encyclopedia of Integer Sequences. A376255 · Table of indexed values](https://oeis.org/A376255/b376255.txt)

## Use of prior work

### Scope of the progression and density results

[D. Larsen, Theorem 1 and Proposition 1](https://arxiv.org/pdf/2504.09056v2#page=6) distinguish product classes from the construction with a fixed divisor. His [Theorem 2 and the following paragraph](https://arxiv.org/pdf/2504.09056v2#page=54) use the greedy prime sequence of [P. Erdős](https://doi.org/10.1017/S144678870002632X) and credit C. Pomerance for the unrestricted density observation. The argument in a reduced class gives its own proof of the divergence needed there.

For exact counts we use the included proofs of [the product estimate](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-022) and [the quota theorem](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-032). The analytic inputs include the [character estimate at a fixed revision](https://github.com/JENW1N/erdos1057-lean/blob/fd7bc2cac0e0518406be9eb6f07b29cb5239b0e3/standalone/Challenge.lean#L354508) and [Hughes, Theorems 3 and 5](https://arxiv.org/pdf/2612.15815v1#page=2). See [A376255](https://oeis.org/A376255) for the strong condition and [A294912](https://oeis.org/A294912) for the four congruences.

### Auxiliary primes and the last character sum

For the two auxiliary primes see [Alford, Granville and Pomerance, (0.3)](https://math.dartmouth.edu/~carlp/PDF/paper95.pdf#page=3), [Bombieri–Vinogradov](https://ford126.web.illinois.edu/sieve2023.pdf#page=35) and [Larsen, Lemma 18](https://arxiv.org/pdf/2504.09056v2#page=50). For the estimate with characters of bounded order see [Lamzouri, Lemma 2.6 and Remark 2.7, citing Elliott](https://arxiv.org/pdf/1503.07196#page=8).

## Within the volume

Links to other entries use the v1.0.0 tag. See the [local texts](README.md) for this entry.

- [PC-MPRS-01-016](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-016) · A lower bound for Carmichael numbers in arithmetic progressions · Cited in the local documents
- [PC-MPRS-01-020](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-020) · Carmichael numbers with prescribed progressions for the factors and the product · Cited in the local documents
- [PC-MPRS-01-024](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-024) · Composite solutions to two Euler conditions and the Fermat and Lucas tests · Cited in the local documents
- [PC-MPRS-01-028](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-028) · Decomposing A294912 and testing an extra divisibility condition · Cited in the local documents
- [PC-MPRS-01-033](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-033) · Fixed powers of two as first parameters in the Two Parameter test · Cited in the local documents
- [PC-MPRS-01-037](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-037) · Limit points of the totient ratio with restricted prime factors · Related study
- [PC-MPRS-01-043](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-043) · Simultaneous Fermat-Frobenius conditions with invertible square differences · Cited in the local documents
- [PC-MPRS-01-046](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-046) · The least composite omitted by the extra condition on A294912 · Related study
- [PC-MPRS-01-019](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-019) · Carmichael counts with a growing smoothness parameter
- [PC-MPRS-01-035](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-035) · Four residue conditions for Carmichael numbers of given length
