# Sources and related results

[Entry](README.md) · [Reproduction](REPRODUCE.md)

## Source list

1. [OEIS Foundation. The On-Line Encyclopedia of Integer Sequences. A002997](https://oeis.org/A002997)
2. [OEIS Foundation. The On-Line Encyclopedia of Integer Sequences. A376255](https://oeis.org/A376255)
3. [OEIS Foundation. The On-Line Encyclopedia of Integer Sequences. A294912](https://oeis.org/A294912)
4. [Daniel Larsen (2025). Carmichael Numbers in All Possible Arithmetic Progressions. arXiv:2504.09056v2 · PDF p. 6](https://arxiv.org/pdf/2504.09056v2#page=6)
5. [Daniel Larsen (2025). Carmichael Numbers in All Possible Arithmetic Progressions. arXiv:2504.09056v2 · PDF p. 50](https://arxiv.org/pdf/2504.09056v2#page=50)
6. [A. J. van der Poorten and A. Rotkiewicz (1980). On strong pseudoprimes in arithmetic progressions. Journal of the Australian Mathematical Society. Series A. Pure Mathematics and Statistics 29 · doi:10.1017/S1446788700021315](https://doi.org/10.1017/S1446788700021315)
7. [Robert Baillie, Andrew Fiori and Samuel S. Wagstaff Jr. (2020). Strengthening the Baillie-PSW primality test. arXiv:2006.14425 · PDF p. 19](https://arxiv.org/pdf/2006.14425#page=19)
8. [Suvajit Das (2026). Prescribed 2-Adic Spectral Cores and Gate-Controlled Shattering of Carmichael Numbers. doi:10.5281/zenodo.21856041](https://doi.org/10.5281/zenodo.21856041)
9. [W. R. Alford, A. Granville and C. Pomerance. There are infinitely many Carmichael numbers · PDF p. 3](https://math.dartmouth.edu/~carlp/PDF/paper95.pdf#page=3)
10. [Youness Lamzouri (2015). Large values of L(1, χ) for k-th order characters χ and applications to character sums. arXiv:1503.07196 · PDF p. 8](https://arxiv.org/pdf/1503.07196#page=8)
11. [P. D. T. A. Elliott (1970). On the mean value of f(p). Proceedings of the London Mathematical Society s3-21 · doi:10.1112/plms/s3-21.1.28](https://doi.org/10.1112/plms/s3-21.1.28)
12. [J. S. Milne. Class field theory. Version 4.03 (2020) · PDF p. 256](https://www.jmilne.org/math/CourseNotes/CFT.pdf#page=256)

## Use of prior work

### Scope of the progression and density results

[D. Larsen, Theorem 1 and Proposition 1](https://arxiv.org/pdf/2504.09056v2#page=6) distinguish product classes from the construction with a fixed divisor. His [Theorem 2 and the following paragraph](https://arxiv.org/pdf/2504.09056v2#page=54) use the greedy prime sequence of [P. Erdős](https://doi.org/10.1017/S144678870002632X) and credit C. Pomerance for the unrestricted density observation. The argument in a reduced class gives its own proof of the divergence needed there.

For exact counts we use the included proofs of [the product estimate](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-022) and [the quota theorem](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-032). The analytic inputs include the [character estimate at a fixed revision](https://github.com/JENW1N/erdos1057-lean/blob/fd7bc2cac0e0518406be9eb6f07b29cb5239b0e3/standalone/Challenge.lean#L354508) and [Hughes, Theorems 3 and 5](https://arxiv.org/pdf/2612.15815v1#page=2). See [A376255](https://oeis.org/A376255) for the strong condition and [A294912](https://oeis.org/A294912) for the four congruences.

### Auxiliary primes and the last character sum

For the two auxiliary primes see [Alford, Granville and Pomerance, (0.3)](https://math.dartmouth.edu/~carlp/PDF/paper95.pdf#page=3), [Bombieri–Vinogradov](https://ford126.web.illinois.edu/sieve2023.pdf#page=35) and [Larsen, Lemma 18](https://arxiv.org/pdf/2504.09056v2#page=50). For the estimate with characters of bounded order see [Lamzouri, Lemma 2.6 and Remark 2.7, citing Elliott](https://arxiv.org/pdf/1503.07196#page=8).

### The precise character estimate

The operative reference is [Lamzouri, Lemma 2.6 and Remark 2.7](https://arxiv.org/pdf/1503.07196#page=8). Lamzouri attributes the estimate to Elliott. Here the order is a power of two and the integers are odd and squarefree. For distinct integers an odd prime dividing just one is unramified in the cyclotomic field and gives valuation 1 or the order minus 1 in the power test. This excludes all off-diagonal pairs from the exceptional term. The original article by Elliott was identified bibliographically.

## Within the volume

Links to other entries use the v1.0.0 tag. See the [local texts](README.md) for this entry.

- [PC-MPRS-01-016](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-016) · A lower bound for Carmichael numbers in arithmetic progressions · Cited in the local documents
- [PC-MPRS-01-024](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-024) · Composite solutions to two Euler conditions and the Fermat and Lucas tests · Cited in the local documents
- [PC-MPRS-01-028](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-028) · Decomposing A294912 and testing an extra divisibility condition · Cited in the local documents
- [PC-MPRS-01-031](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-031) · Exponent counts on the negative branch and prescribed common divisors · Related study
- [PC-MPRS-01-033](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-033) · Fixed powers of two as first parameters in the Two Parameter test · Cited in the local documents
- [PC-MPRS-01-037](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-037) · Limit points of the totient ratio with restricted prime factors · Related study
- [PC-MPRS-01-043](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-043) · Simultaneous Fermat-Frobenius conditions with invertible square differences · Cited in the local documents
- [PC-MPRS-01-048](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-048) · Two branches of A376255 and the least fixed factor 886281 · Related study
- [PC-MPRS-01-019](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-019) · Carmichael counts with a growing smoothness parameter
- [PC-MPRS-01-035](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-035) · Four residue conditions for Carmichael numbers of given length
