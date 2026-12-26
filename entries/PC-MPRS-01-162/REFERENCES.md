# Sources and related results

[Entry](README.md) · [Reproduction](REPRODUCE.md)

## Source list

1. [O. J. Said Duran. Balanced merging of consecutive integers under the maps (qx+r)/2. The merging equation, single-step families and exact counts beyond negative drift. Zenodo 25061681 · PDF p. 8](https://zenodo.org/records/25061681/files/said-duran-2026-qxr-balanced-merging.pdf#page=8)

## Use of prior work

### Comparison with another public calculation

See [Section 4 of the rStation post by cassian_mahler](https://rstation.ai/r/collatz/posts/206). It reports the two-term asymptotic for Mersenne multipliers, the multiplicative order obstruction, a witness for multiplier 25, and an explicit family for powers of two plus one. It requests a witness for 29. These are overlaps in the stated results. The post does not serve as a premise for the proofs here. The numbering follows [Said Duran, page 8](https://zenodo.org/records/25061681/files/said-duran-2026-qxr-balanced-merging.pdf#page=8), where the existence question is 7.3 and the Mersenne asymptotic is 7.4.

### Counting framework and the offset assumption

The first-arrival identity follows from [Said Duran, Theorem A](https://doi.org/10.5281/zenodo.25061681) by keeping the initial difference in the affine expansion. [Kevin Woods, Theorem 1.10](https://arxiv.org/pdf/1211.0020#page=3) relates Presburger counting functions to rational series and piecewise quasi-polynomials. Here the explicit decomposition into exponent gaps gives denominator factors and an ordinary eventual polynomial for the sum over times. The one-pair examples in Section 12 use a prescribed offset, which can depend on the multiplier.

Theorems 1 and 2 of this paper contain the two first classes and the leading constant for the family $2^j+1$. The extension in [PC-MPRS-01-161](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-161) gives another proof for the shorter time interval through $5j-4$. These conclusions overlap.

## Within the volume

Links to other entries use the v1.0.0 tag. See the [local texts](README.md) for this entry.

- [PC-MPRS-01-160](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-160) · First coalescence classes for multipliers of the form 2^j + 1 · Related study
