# Sources and related results

[Entry](README.md) · [Reproduction](REPRODUCE.md)

## Source list

1. [Andrew Granville with Claude (2026). The number of Carmichael numbers up to x. arXiv:2612.25606v1 · PDF p. 2](https://arxiv.org/pdf/2612.25606v1#page=2)
2. [Erdős Problems. Problem 1057](https://www.erdosproblems.com/1057)
3. [JENW1N. Erdős problem 1057. Standalone Lean statements and proofs · L354470](https://github.com/JENW1N/erdos1057-lean/blob/fd7bc2cac0e0518406be9eb6f07b29cb5239b0e3/standalone/Challenge.lean#L354470)
4. [JENW1N. Erdős problem 1057. Character estimate in WeakCandidateTarget.lean · L10–L60](https://github.com/JENW1N/erdos1057-lean/blob/fd7bc2cac0e0518406be9eb6f07b29cb5239b0e3/modular/src/WeakCandidateTarget.lean#L10-L60)
5. [OpenAI. The Poisson–Dirichlet law for prime predecessors](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-Poisson-Dirichlet-Law-for-Prime-Predecessors-September-24-2026)

## Use of prior work

### Fixed and varying smoothness exponents

[J. S. Padhi, *The least Carmichael multiple of an integer*, Theorem 2](https://hexagonmath.org/pdf/2612.03197v1#page=2) counts primes in $(2x,5x]$ whose predecessors have no prime factor greater than $x^\delta$ and avoid a prescribed sparse set of primes. The statement fixes $0<\delta<1/4$. Even with the exceptional set empty, it gives no rate for the error as $\delta$ tends to zero. Hypothesis (H) in this paper requires a growing ratio of logarithms and a lower bound with a specified weight. A fixed-exponent count alone does not imply (H).

### The character input and its use

The [analytic guide](papers/support-01.md) identifies the original declarations. In the [zero-free statement](https://github.com/JENW1N/erdos1057-lean/blob/fd7bc2cac0e0518406be9eb6f07b29cb5239b0e3/standalone/Challenge.lean#L354470) and the [prime sum theorem](https://github.com/JENW1N/erdos1057-lean/blob/fd7bc2cac0e0518406be9eb6f07b29cb5239b0e3/standalone/Challenge.lean#L354508) the relevant namespace is Bounty.WeakZeroFree. A similarly named declaration earlier in the same file uses a different exponent. [Sutherland's verification report](https://math.mit.edu/~drew/shortgrh/) concerns the stronger assertion about nontrivial zeros of primitive Dirichlet functions. These checks are external. The local derivation of the character estimate uses the weaker threshold.

[Granville with Claude, Proposition 1.4](https://arxiv.org/pdf/2612.25606v1#page=2) supplies the comparison for the method of completion. See [the proof on p. 3](https://arxiv.org/pdf/2612.25606v1#page=3). The fixed-ratio result for [prime predecessors](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-Poisson-Dirichlet-Law-for-Prime-Predecessors-September-24-2026) and the comparisons of [Hughes, Theorems 3 and 5](https://arxiv.org/pdf/2612.15815v1#page=2) have different quantitative scopes. The proposed arguments make no priority claim.

### Inputs and verification limits

The [primitive Dirichlet zero theorem](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/FormalConjectures.lean#L166-L185) in OpenAI’s solution covers all conductors, including conductor one. The exclusion of nonpositive integers leaves the open critical strip intact. See [Andrew Sutherland’s report on the external checks](https://math.mit.edu/~drew/erh/). No local replay of the external development is claimed.

## Within the volume

Links to other entries use the v1.0.0 tag. See the [local texts](README.md) for this entry.

- [PC-MPRS-01-013](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-013) · Maximal fibers of four arithmetic functions · Cited in the local documents
- [PC-MPRS-01-015](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-015) · A logarithmic bound for the least Carmichael number with a given length · Cited in the local documents
- [PC-MPRS-01-017](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-017) · An equivalence between higher-order counts and lower bounds for prime weights · Cited in the local documents
- [PC-MPRS-01-018](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-018) · Candidate counts for three searches of Webster and Webster · Cited in the local documents
- [PC-MPRS-01-019](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-019) · Carmichael counts with a growing smoothness parameter · Cited in the local documents
- [PC-MPRS-01-022](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-022) · Compatible products of an exact number of primes · Cited in the local documents
- [PC-MPRS-01-023](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-023) · Completing a prescribed unit product with a small reserve of primes · Cited in the local documents
- [PC-MPRS-01-032](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-032) · Feasible prime factor counts in each unit class · Cited in the local documents
- [PC-MPRS-01-034](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-034) · Fixed proportions and endpoints in Conjecture 2b of Granville and Pomerance · Cited in the local documents
- [PC-MPRS-01-036](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-036) · An upper bound and two concentration estimates for Carmichael numbers · Cited in the local documents
- [PC-MPRS-01-038](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-038) · Logarithmic counts of cyclic and Carmichael numbers at fixed positive excess · Cited in the local documents
- [PC-MPRS-01-039](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-039) · Minimum size, support and parity with prescribed power signs · Cited in the local documents
- [PC-MPRS-01-045](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-045) · Weighted counts of Carmichael numbers by a maximal divisor · Cited in the local documents
- [PC-MPRS-01-047](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-047) · Three logarithmic counts in shrinking windows · Cited in the local documents
- [PC-MPRS-01-049](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-049) · Two-term logarithmic asymptotics and a limit law for exact lengths · Cited in the local documents
- [PC-MPRS-01-050](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-050) · Weighted primes with a prescribed divisor condition on either neighbor · Cited in the local documents
- [PC-MPRS-01-035](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-035) · Four residue conditions for Carmichael numbers of given length
