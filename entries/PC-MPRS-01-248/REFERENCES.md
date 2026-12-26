# Sources and related results

[Entry](README.md) · [Reproduction](REPRODUCE.md)

## Source list

1. [F. Daly. Biasing with an independent increment. Gaussian approximations and proximity of Poisson mixtures. ALEA 23 (2026), 663–682 · PDF p. 10](https://alea.impa.br/articles/v23/23-26.pdf#page=10)
2. [R. Arratia, A. D. Barbour and S. Tavaré. A tale of three couplings. Poisson–Dirichlet and GEM approximations for random permutations. Combinatorics, Probability and Computing 15 (2006), 31–62 · PDF p. 14](https://www.columbia.edu/cu/simontavare/STpapers-pdf/ABT06.pdf#page=14)

## Use of prior work

### Enclosed papers

The version links below identify the intended first release. The copies included here can be read offline.

- [PC-MPRS-01-246](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-246) · The sign of the bias in A368246 · [Local copy](papers/related-246.pdf)
- [PC-MPRS-01-245](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-245) · The leading term in a strong Dickman local limit theorem · [Local copy](papers/related-245.pdf)

### Sources for the argument

In [Daly, Theorem 3.2](https://alea.impa.br/articles/v23/23-26.pdf#page=8) the mixing distributions must be infinitely divisible. The application in [(3.5) and (3.6)](https://alea.impa.br/articles/v23/23-26.pdf#page=10) uses a bounded Bernoulli sum. For the occupancy coupling see [Arratia, Barbour and Tavaré, equations (6.2) and (6.3)](https://www.columbia.edu/cu/simontavare/STpapers-pdf/ABT06.pdf#page=14). For the convex-order metric identity see [Boutsikas and Vaggelatou](https://doi.org/10.1239/AAP/1025131222).

[OpenAI, Theorem 1.1](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Schanuels-conjecture-December-11-2026/paper.pdf) states the complex Schanuel bound. See [the formalization scope](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/docs/382.md) and [Sutherland's challenge checks](https://math.mit.edu/~drew/schanuel/). Sutherland reports that every challenge passed the individual checks. A supplementary replay of the full build with the Lean kernel ran out of memory. The corresponding lean4lean replay succeeded. We use the stated result only for the final arithmetic refinement of the oscillation law. The checks were not repeated here.

## Within the volume

Links to other entries use the v1.0.0 tag. See the [local texts](README.md) for this entry.

- [PC-MPRS-01-240](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-240) · A correction to the proof of Daly's inequality (3.6) · Related study
- [PC-MPRS-01-242](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-242) · Error estimates for Bernoulli, Poisson and Dickman laws · Related study
- [PC-MPRS-01-245](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-245) · The leading term in a strong Dickman local limit theorem · Related study
