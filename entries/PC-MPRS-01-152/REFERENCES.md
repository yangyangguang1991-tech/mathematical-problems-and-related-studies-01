# Sources and related results

[Entry](README.md) · [Reproduction](REPRODUCE.md)

## Source list

1. [O. J. Said Duran. Balanced merging of consecutive integers under the maps (qx+r)/2. The merging equation, single-step families and exact counts beyond negative drift. Zenodo 25061681 · PDF p. 8](https://zenodo.org/records/25061681/files/said-duran-2026-qxr-balanced-merging.pdf#page=8)

## Use of prior work

### Links to supporting entries

- [PC-MPRS-01-167](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-167) · One or two odd steps and short windows of even steps

### Comparison with another public calculation

See [Section 4 of the rStation post by cassian_mahler](https://rstation.ai/r/collatz/posts/206). It reports the two-term asymptotic for Mersenne multipliers, the multiplicative order obstruction, a witness for multiplier 25, and an explicit family for powers of two plus one. It requests a witness for 29. These are overlaps in the stated results. The post does not serve as a premise for the proofs here. The numbering follows [Said Duran, page 8](https://zenodo.org/records/25061681/files/said-duran-2026-qxr-balanced-merging.pdf#page=8), where the existence question is 7.3 and the Mersenne asymptotic is 7.4.

### Precise inputs to the linear bound

[Bauer and Bennett, Table (1.18), p. 215](https://personal.math.ubc.ca/~bennett/BaB.pdf#page=7) and [Corollary 1.7, p. 216](https://personal.math.ubc.ca/~bennett/BaB.pdf#page=8) give 1.48 at base two and two exceptional exponents, 3 and 15. The argument applies the bound only above 15. [Said Duran, Theorem A](https://zenodo.org/records/25061681/files/said-duran-2026-qxr-balanced-merging.pdf#page=2) and [Question 7.3](https://zenodo.org/records/25061681/files/said-duran-2026-qxr-balanced-merging.pdf#page=8) give the model and the existence question. [The rStation post, Section 4](https://rstation.ai/r/collatz/posts/206) also gives the multiplicative-order obstruction. The numerical tables in this entry are checked by exact product and order certificates. The auxiliary data were generated with SymPy. The distributed verification programs have no SymPy dependency.

### Inputs to the two-odd-step analysis

[The linear bound](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-149) includes the elementary exclusion below twice the binary logarithm rounded down for three or more odd steps. This exclusion is reproduced in the appendix to the two-odd-step paper. [The square equation](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-177) supplies the two additional classification statements identified as hypotheses in Section 5 of that paper. Its unconditional multiplicity theorem and the finite calculation do not use those statements.
