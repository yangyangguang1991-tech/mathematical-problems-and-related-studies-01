# Sources and related results

[Entry](README.md) · [Reproduction](REPRODUCE.md)

## Source list

1. [OEIS Foundation. The On-Line Encyclopedia of Integer Sequences. A006931](https://oeis.org/A006931)
2. [OEIS Foundation. The On-Line Encyclopedia of Integer Sequences. A394179](https://oeis.org/A394179)
3. [OEIS Foundation. The On-Line Encyclopedia of Integer Sequences. A135717](https://oeis.org/A135717)
4. [OEIS Foundation. The On-Line Encyclopedia of Integer Sequences. A329468](https://oeis.org/A329468)
5. [D. Larsen and T. Wright. Carmichael numbers with a specified number of prime factors. Integers 26 (2026), A15 · PDF p. 1](https://math.colgate.edu/~integers/aap15/aap15.pdf#page=1)
6. [Daniel Larsen (2025). Carmichael Numbers in All Possible Arithmetic Progressions. arXiv:2504.09056v2 · PDF p. 17](https://arxiv.org/pdf/2504.09056v2#page=17)
7. [W. R. Alford, A. Granville and C. Pomerance. There are infinitely many Carmichael numbers · PDF p. 3](https://math.dartmouth.edu/~carlp/PDF/paper95.pdf#page=3)
8. [Jonathan Webster and Sylvia Webster (2026). The least Carmichael numbers with k prime factors. arXiv:2611.21013 · PDF p. 8](https://arxiv.org/pdf/2611.21013#page=8)
9. [Erdős Problems. Problem 1057](https://www.erdosproblems.com/1057)

## Use of prior work

### Sieve, selection and normalization

The sieve input is [D. Larsen, Lemma 1](https://arxiv.org/pdf/2504.09056v2#page=9). The selection method is developed in [his Proposition 3 and its proof](https://arxiv.org/pdf/2504.09056v2#page=17). [Alford, Granville and Pomerance, p. 705](https://math.dartmouth.edu/~carlp/PDF/paper95.pdf#page=3) define the progression condition in (0.3) and give the range used here via Section 2. The other distribution input is [Bombieri–Vinogradov](https://ford126.web.illinois.edu/sieve2023.pdf#page=35).

For the length problem see [Larsen and Wright, Theorem 1](https://math.colgate.edu/~integers/aap15/aap15.pdf#page=1). Their [parameter example and Definition 2](https://math.colgate.edu/~integers/aap15/aap15.pdf#page=5), [equations (1) and (3)](https://math.colgate.edu/~integers/aap15/aap15.pdf#page=6) and [use of the multiplier range](https://math.colgate.edu/~integers/aap15/aap15.pdf#page=7) specify the precise distribution questions. Compare the [preprint, Proposition 2](https://arxiv.org/pdf/2510.16632#page=5) and the [journal deposit](https://zenodo.org/records/23018145). The conditional distribution argument in [PC-MPRS-01-029](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-029) distinguishes an atom at one from nonidentity values. The construction does not assume the disputed estimates.

### Prime classes and odd-order reduction

[Banks, Güloğlu and Yeager, Theorem 1.1](https://doi.org/10.4153/CMB-2012-034-x) prove infinitude for a fixed conjugacy class. Their [Theorem 4.1](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/3578BAD37249E537446DC9BF9A736205/S0008439500006743a.pdf/carmichael_meets_chebotarev.pdf#page=5) imposes one modulo the auxiliary integer. The argument for arbitrary reduced classes uses [Thorner and Zaman, Theorem 1.4](https://msp.org/ant/2019/13-5/ant-v13-n5-p02-p.pdf#page=6) and the uniqueness statement immediately before it. The field fixed by the abelian subgroup stays constant when a cyclotomic prime is deleted.

For the multiplicative order problem at a prime see [Debry and Perucca, Theorem 3](https://arxiv.org/pdf/1312.6620v2#page=3) and [Sgobba, Theorem 1](https://arxiv.org/pdf/2110.08911#page=2). The count with a prescribed number of prime factors is separate. The restricted sequence and its minima are [A329468](https://oeis.org/A329468) and [A394179](https://oeis.org/A394179). The reverse count over bases is related to [A329759](https://oeis.org/A329759).

### Auxiliary primes and the last character sum

For the two auxiliary primes see [Alford, Granville and Pomerance, (0.3)](https://math.dartmouth.edu/~carlp/PDF/paper95.pdf#page=3), [Bombieri–Vinogradov](https://ford126.web.illinois.edu/sieve2023.pdf#page=35) and [Larsen, Lemma 18](https://arxiv.org/pdf/2504.09056v2#page=50). For the estimate with characters of bounded order see [Lamzouri, Lemma 2.6 and Remark 2.7, citing Elliott](https://arxiv.org/pdf/1503.07196#page=8).

## Within the volume

Links to other entries use the v1.0.0 tag. See the [local texts](README.md) for this entry.

- [PC-MPRS-01-020](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-020) · Carmichael numbers with prescribed progressions for the factors and the product · Related study
- [PC-MPRS-01-021](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-021) · Character bounds for fixed-length divisors under square-unit conditions · Cited in the local documents
- [PC-MPRS-01-029](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-029) · Distribution of divisors of a fixed length with overlapping moduli · Cited in the local documents
- [PC-MPRS-01-030](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-030) · Even lengths with prime factors in a prescribed reduced residue class · Cited in the local documents
- [PC-MPRS-01-037](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-037) · Limit points of the totient ratio with restricted prime factors · Related study
- [PC-MPRS-01-040](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-040) · Power signs at the odd part for several bases · Related study
- [PC-MPRS-01-042](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-042) · Shifted primes with controlled multiplicities and character sums · Cited in the local documents
- [PC-MPRS-01-015](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-015) · A logarithmic bound for the least Carmichael number with a given length
