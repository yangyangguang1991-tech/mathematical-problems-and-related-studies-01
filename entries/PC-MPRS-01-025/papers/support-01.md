# Theorems and hypotheses for the Carmichael counting estimates

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-025](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-025) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

The following guide separates the upper bounds, the prime supply condition and the argument that completes a product in a prescribed residue class. Each link identifies a companion entry in the same volume. Symbols are local to each argument.

## Upper bounds

- [PC-MPRS-01-045](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-045) uses Korselt's criterion, a congruence for the complementary divisor, a short-divisor bound and a sum over partitions of the full prime powers in a modulus. The classical congruence argument is in [Pomerance, Selfridge and Wagstaff, p. 1014](https://math.dartmouth.edu/~carlp/PDF/paper25.pdf#page=12). The parameter $K$ counts prime factors of $\lambda(d)$ for the selected divisor $d$.
- [PC-MPRS-01-050](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-050) uses [Pascadi, Theorem 6.4](https://arxiv.org/pdf/2505.00653v2#page=38) with the rational residue $\pm\overline{du}$ and parameter $A=0$. In its central range $\log(du)=o(\log x')$, $(\log x')^C\le y\le(x')^{1/C}$ and the level is at most $(x')^{5/8-\epsilon}$. A restricted Selberg quadratic form keeps the multiplicities in the progression errors small. The explicit constant $16/5$ comes from twice the reciprocal of $5/8$.
- [Harper, Theorem 1](https://arxiv.org/pdf/1208.5992v1#page=3) allows a level below $1/2$ in the same analysis, giving the alternative constant 4. For the order of magnitude a separate argument uses the [multiplicative large sieve](https://arxiv.org/pdf/2504.09056v2#page=20) and elementary alternating sums. A reference to the linear sieve in a source list is background. The calculation of the explicit constant here diagonalizes the quadratic form directly.
- [PC-MPRS-01-036](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-036) keeps the implicitly defined positive solution $I(s_0)=\log\log X$. Earlier estimates appear in [Pomerance, equations (13)–(16)](https://math.dartmouth.edu/~carlp/PDF/paper32.pdf#page=4) and the Rankin method in [Canfield, Erdős and Pomerance, Theorem 5.1](https://math.dartmouth.edu/~carlp/PDF/paper39.pdf#page=19). The upper estimates require no supply of primes with smooth predecessors. A concentration conclusion relative to the actual number of Carmichael numbers requires a sufficiently strong lower bound.
- [PC-MPRS-01-013](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-013) estimates maximal fibers. For products one prescribes a total exponent. For least common multiples the upper bound retains only the requirement that certain prime factors appear. [Pomerance, Selfridge and Wagstaff, Lemma 2](https://math.dartmouth.edu/~carlp/PDF/paper25.pdf#page=10), [Pomerance, (15) and (16)](https://math.dartmouth.edu/~carlp/PDF/paper32.pdf#page=5), [Akande](https://arxiv.org/abs/2401.04073) and [Pollack](https://www.pollack-math.net/smalllambda.pdf) provide the historical comparison.

## The separate input for completion

For [PC-MPRS-01-023](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-023) the analytic input is a uniform bound for every primitive nonprincipal character $\chi$ of conductor $f$ and every real $x\ge2$,

$$
 \left|\sum_{p\le x}\chi(p)\log p\right|\ll x^{95/96}\log(fx).
$$

The source is the work of Jensen Kohlmeyer, Liam Kruer, Will Howe and Grant Huffman. Substitute [actual_zero_free](https://github.com/JENW1N/erdos1057-lean/blob/fd7bc2cac0e0518406be9eb6f07b29cb5239b0e3/standalone/Challenge.lean#L354470) into [primitive_twistedTheta_power_saving_linear_log](https://github.com/JENW1N/erdos1057-lean/blob/fd7bc2cac0e0518406be9eb6f07b29cb5239b0e3/standalone/Challenge.lean#L354508). The zero-free threshold in this source is $23/24$. The [modular source](https://github.com/JENW1N/erdos1057-lean/blob/fd7bc2cac0e0518406be9eb6f07b29cb5239b0e3/modular/src/WeakCandidateTarget.lean#L10-L60) uses the same threshold.

The [verification report](https://github.com/JENW1N/erdos1057-lean/blob/fd7bc2cac0e0518406be9eb6f07b29cb5239b0e3/verification/standalone-2026-10-10/report.md) concerns the original counting limit in the standalone formalization. It does not certify the higher precision formulas or the distribution of smooth shifted primes used here.

## Conditional lower estimates

[PC-MPRS-01-025](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-025) assumes a lower bound for a weighted prime sum in a specified window, in addition to the completion estimate. [PC-MPRS-01-017](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-017) distinguishes the necessity of a prime-supply condition from sufficiency using completion. An equivalence does not establish either member. [Granville with Claude, Theorems 1.1](https://arxiv.org/pdf/2612.25606v1#page=1)–[1.3](https://arxiv.org/pdf/2612.25606v1#page=2) give the counting limit and separate conditional refinements. In particular, a result for each fixed smoothness ratio does not imply a uniform estimate in the growing window.
