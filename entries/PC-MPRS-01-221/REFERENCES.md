# Sources and related results

[Entry](README.md) · [Reproduction](REPRODUCE.md)

## Source list

1. [Scott D. Hughes (2026). Two-point Chowla and multiplicative functions at shifted primes. arXiv:2612.15815](https://arxiv.org/abs/2612.15815)
2. [Andrei K. Svinin (2026). On a certain arithmetic function defined via Bernoulli numbers. arXiv:2607.18607](https://arxiv.org/abs/2607.18607)

## Use of prior work

### Inputs for the short-interval estimates

- [Chen, Gupta and Li, Theorem 1.2](https://arxiv.org/pdf/2507.08296v2#page=3). The smooth-modulus clause gives 30/13. The proof takes the auxiliary height larger than all moduli before using this clause.
- [Hughes, Theorem 3](https://arxiv.org/pdf/2612.15815v1#page=2). The marked-prime count uses the shift minus one and splits the weight into a fixed number of bounded multiplicative functions.
- [Khalé, Theorem 1.1](https://arxiv.org/pdf/2210.06457#page=1) and [Koukoulopoulos, Section 2](https://arxiv.org/pdf/1405.6592#page=7) supply the large-height region and a truncated explicit formula.

### Inputs and verification limits

The [primitive Dirichlet zero theorem](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/FormalConjectures.lean#L166-L185) in OpenAI’s solution covers all conductors, including conductor one. The exclusion of nonpositive integers leaves the open critical strip intact. See [Andrew Sutherland’s report on the external checks](https://math.mit.edu/~drew/erh/). No local replay of the external development is claimed.

[Hughes, Theorem 3](https://arxiv.org/pdf/2612.15815#page=2) permits bounded multiplicative functions varying with the scale. The [formal project at a fixed revision](https://github.com/scottdhughes/chowla-shifted-primes-lean/tree/3bf815d9b2b0d058bfa353e9a12ff611e55888d8) identifies four analytic inputs to the comparison, concerning zeta, Hurwitz zeta, a zero-free region and the Siegel–Walfisz theorem. We use the preprint as a mathematical reference. No local formal verification of its proof or this application is claimed.

The initial-prime extension cited in the companion paper is proved in [entry 222](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-222).

## Within the volume

Links to other entries use the v1.0.0 tag. See the [local texts](README.md) for this entry.

- [PC-MPRS-01-229](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-229) · Consecutive primes with a sparse set of forbidden factors · Related study
