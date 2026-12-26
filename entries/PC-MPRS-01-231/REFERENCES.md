# Sources and related results

[Entry](README.md) · [Reproduction](REPRODUCE.md)

## Source list

1. [Scott D. Hughes (2026). Two-point Chowla and multiplicative functions at shifted primes. arXiv:2612.15815](https://arxiv.org/abs/2612.15815)
2. [Andrei K. Svinin (2026). On a certain arithmetic function defined via Bernoulli numbers. arXiv:2607.18607](https://arxiv.org/abs/2607.18607)

## Use of prior work

### Sources for the argument

[Svinin's second version](https://arxiv.org/pdf/2607.18607v2#page=8) poses the class questions. A [finite criterion registration](https://github.com/the-omega-institute/trureturing/issues/45460) proposes the same unrestricted nonemptiness test. See also the [infinitude discussion](https://github.com/the-omega-institute/trureturing/issues/26760), [Kellner and Sondow, formula (14)](https://math.colgate.edu/~integers/s95/s95.pdf#page=7), and the [separate treatment of progressions](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-235). [Erdős, equations (36) and (37)](https://www.renyi.hu/~p_erdos/1961-10.pdf#page=7) gives the greedy product used for the fixed-layer constants.

[Hughes, Theorem 3](https://arxiv.org/pdf/2612.15815#page=2) compares a weighted sum over primes with its elementary sifted model for a multiplicative function bounded by one. The comparison is uniform in that function, including dependence on the scale. The extremal result also uses [Granville and Soundararajan, Theorem 5](https://arxiv.org/pdf/math/0308009#page=14). The proofs here are applications of those estimates. No local Lean build or independent verification of the analytic preprint is claimed.

### Inputs and verification limits

[Hughes, Theorem 3](https://arxiv.org/pdf/2612.15815#page=2) permits bounded multiplicative functions varying with the scale. The [formal project at a fixed revision](https://github.com/scottdhughes/chowla-shifted-primes-lean/tree/3bf815d9b2b0d058bfa353e9a12ff611e55888d8) identifies four analytic inputs to the comparison, concerning zeta, Hurwitz zeta, a zero-free region and the Siegel–Walfisz theorem. We use the preprint as a mathematical reference. No local formal verification of its proof or this application is claimed.

## Within the volume

Links to other entries use the v1.0.0 tag. See the [local texts](README.md) for this entry.

- [PC-MPRS-01-239](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-239) · The range of Svinin's function and its sparse strata · Related study
