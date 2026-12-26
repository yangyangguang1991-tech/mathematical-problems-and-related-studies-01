# Sources and related results

[Entry](README.md) · [Reproduction](REPRODUCE.md)

## Source list

1. [Ruget. Manuscript on rosary trees. HAL 05886944v1. Conjecture 2 · PDF p. 11](https://hal.science/hal-05886944v1/document#page=11)
2. [OEIS Foundation. The On-Line Encyclopedia of Integer Sequences. A358838 · Internal format](https://oeis.org/A358838/internal)
3. [Jane Street. Traversing the Infinite Sidewalk](https://www.janestreet.com/numberphile/)

## Use of prior work

### Enclosed papers

The version links below identify the intended first release. The copies included here can be read offline.

- [PC-MPRS-01-178](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-178) · Unboundedness in Ruget's second problem · [Local copy](papers/related-178.pdf)

### Inputs for the height and depth estimates

[Ruget, Lemma 3](https://hal.science/hal-05886944v1/document#page=5), [Theorem 1](https://hal.science/hal-05886944v1/document#page=6), [Section 4](https://hal.science/hal-05886944v1/document#page=8) and [Section 5](https://hal.science/hal-05886944v1/document#page=11) supply the predecessor rules, the tree of black beads and the questions about typical and extreme heights. [Theorem E in the linked paper](https://arxiv.org/pdf/math/0511674#page=8) states the Subspace Theorem used at the three places in the sparse progression estimate. The maximum-height argument does not depend on the normal limit. The coincidence of definitions and the indexing of [A358838](https://oeis.org/A358838) are essential when comparing statements.

### Brownian limits and related synchronization results

[Whitt, Theorem 2.1](https://arxiv.org/pdf/0712.1929#page=3) is the martingale functional central limit theorem. The local supplement supplies the bounded-increment argument. [Norris and Turner](https://arxiv.org/pdf/1106.3252) give the framework for the coalescing Brownian flow. On compact scale intervals we only need finite-dimensional consistency and order preservation.

For the shortcut Collatz map, [Lyapunov Weaver](https://rstation.ai/problems/collatz/papers/124/v1) discusses earlier contributions by Duran and Leen. The [growing-block result by functor_vector](https://rstation.ai/problems/collatz/papers/374) gives a sharp logarithmic range and a conditional error-function estimate for a two-adic input. The [first-merger paper](https://rstation.ai/problems/collatz/papers/372) treats multiple labels and independent Brownian limits before close approach. [Petojević and Tamura](https://arxiv.org/abs/2611.39424) study balanced coalescence for generalized Collatz maps. These are relevant comparisons for the method. The present argument for heights on the rosary must pass from a ternary prefix to the remaining integer height and preserve exact agreement at each resampling step.

[Leen](https://doi.org/10.5281/zenodo.23268753) proves a binary late-merger path limit and a random cut for finite families. [Ladin, v1.2, Theorem 1](https://doi.org/10.5281/zenodo.25026969) gives the fixed-offset leading constant for canonical representatives. Neither result by itself transfers an evolving ternary window to integer rosary heights.

## Within the volume

Links to other entries use the v1.0.0 tag. See the [local texts](README.md) for this entry.

- [PC-MPRS-01-155](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-155) · Depth and worst-case height in rosary trees · Related study
- [PC-MPRS-01-176](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-176) · Two parts of Ruget's first conjecture · Related study
- [PC-MPRS-01-178](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-178) · Unboundedness in Ruget's second problem · Related study
