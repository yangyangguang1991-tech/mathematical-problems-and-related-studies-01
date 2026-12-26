# Sources and related results

[Entry](README.md) · [Reproduction](REPRODUCE.md)

## Source list

1. [OEIS Foundation. The On-Line Encyclopedia of Integer Sequences. A006931](https://oeis.org/A006931)
2. [OEIS Foundation. The On-Line Encyclopedia of Integer Sequences. A135717](https://oeis.org/A135717)
3. [Jonathan Webster and Sylvia Webster (2026). The least Carmichael numbers with k prime factors. arXiv:2611.21013v1 · PDF p. 8](https://arxiv.org/pdf/2611.21013v1#page=8)
4. [Jonathan Webster and Sylvia Webster (2026). The least Carmichael numbers with k prime factors. arXiv:2611.21013v1 · PDF p. 20](https://arxiv.org/pdf/2611.21013v1#page=20)
5. [D. Larsen and T. Wright. Carmichael numbers with a specified number of prime factors. Integers 26 (2026), A15 · PDF p. 1](https://math.colgate.edu/~integers/aap15/aap15.pdf#page=1)
6. [JENW1N. Erdős problem 1057. Standalone Lean statements and proofs · L354470](https://github.com/JENW1N/erdos1057-lean/blob/fd7bc2cac0e0518406be9eb6f07b29cb5239b0e3/standalone/Challenge.lean#L354470)
7. [JENW1N. Erdős problem 1057. Modular formulation in ExpandedFrontier.lean · L97895](https://github.com/JENW1N/erdos1057-lean/blob/fd7bc2cac0e0518406be9eb6f07b29cb5239b0e3/modular/src/ExpandedFrontier.lean#L97895)

## Use of prior work

### Comparison theorems and their scope

The [character estimate](https://github.com/JENW1N/erdos1057-lean/blob/fd7bc2cac0e0518406be9eb6f07b29cb5239b0e3/standalone/Challenge.lean#L354508) follows from the [weak zero-free statement](https://github.com/JENW1N/erdos1057-lean/blob/fd7bc2cac0e0518406be9eb6f07b29cb5239b0e3/standalone/Challenge.lean#L354470). [Hughes, Theorems 3 and 5](https://arxiv.org/pdf/2612.15815v1#page=2) treat the prime sum with one multiplicative weight. The [analytic supplement](papers/support-01.md) includes a separate proof of the named Möbius sum estimate under the zero-free input and a comparison with [Ford, Theorem 1](https://arxiv.org/pdf/1910.08209#page=1) and [Pollack, Theorem 1.1](https://www.pollack-math.net/brunmultiplicative4.pdf#page=2). The completion argument uses the character bound. Hughes is used for the separate supply of smooth shifted primes in progressions.

[Granville with Claude, Proposition 1.4](https://arxiv.org/pdf/2612.25606v1#page=2) develops the exceptional-character argument for counting. For the unrestricted minimum and its conjectures see [Webster and Webster, p. 8](https://arxiv.org/pdf/2611.21013v1#page=8) and [p. 20](https://arxiv.org/pdf/2611.21013v1#page=20). For the lower bound on the logarithmic excess see [Ford, Theorem 3.4](https://ford126.web.illinois.edu/sieve2023.pdf#page=35). These references identify inputs and comparisons, without a claim of priority.

### Auxiliary primes and the last character sum

For the two auxiliary primes see [Alford, Granville and Pomerance, (0.3)](https://math.dartmouth.edu/~carlp/PDF/paper95.pdf#page=3), [Bombieri–Vinogradov](https://ford126.web.illinois.edu/sieve2023.pdf#page=35) and [Larsen, Lemma 18](https://arxiv.org/pdf/2504.09056v2#page=50). For the estimate with characters of bounded order see [Lamzouri, Lemma 2.6 and Remark 2.7, citing Elliott](https://arxiv.org/pdf/1503.07196#page=8).

## Within the volume

Links to other entries use the v1.0.0 tag. See the [local texts](README.md) for this entry.

- [PC-MPRS-01-018](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-018) · Candidate counts for three searches of Webster and Webster · Cited in the local documents
- [PC-MPRS-01-019](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-019) · Carmichael counts with a growing smoothness parameter · Cited in the local documents
- [PC-MPRS-01-020](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-020) · Carmichael numbers with prescribed progressions for the factors and the product · Related study
- [PC-MPRS-01-021](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-021) · Character bounds for fixed-length divisors under square-unit conditions · Cited in the local documents
- [PC-MPRS-01-022](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-022) · Compatible products of an exact number of primes · Cited in the local documents
- [PC-MPRS-01-027](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-027) · Counting Carmichael numbers with prescribed prime factor classes · Cited in the local documents
- [PC-MPRS-01-029](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-029) · Distribution of divisors of a fixed length with overlapping moduli · Cited in the local documents
- [PC-MPRS-01-030](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-030) · Even lengths with prime factors in a prescribed reduced residue class · Cited in the local documents
- [PC-MPRS-01-032](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-032) · Feasible prime factor counts in each unit class · Cited in the local documents
- [PC-MPRS-01-034](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-034) · Fixed proportions and endpoints in Conjecture 2b of Granville and Pomerance · Cited in the local documents
- [PC-MPRS-01-035](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-035) · Four residue conditions for Carmichael numbers of given length · Related study
- [PC-MPRS-01-038](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-038) · Logarithmic counts of cyclic and Carmichael numbers at fixed positive excess · Cited in the local documents
- [PC-MPRS-01-039](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-039) · Minimum size, support and parity with prescribed power signs · Cited in the local documents
- [PC-MPRS-01-042](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-042) · Shifted primes with controlled multiplicities and character sums · Cited in the local documents
- [PC-MPRS-01-047](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-047) · Three logarithmic counts in shrinking windows · Cited in the local documents
- [PC-MPRS-01-049](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-049) · Two-term logarithmic asymptotics and a limit law for exact lengths · Cited in the local documents
