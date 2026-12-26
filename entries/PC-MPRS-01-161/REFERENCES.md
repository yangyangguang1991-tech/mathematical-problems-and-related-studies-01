# Sources and related results

[Entry](README.md) · [Reproduction](REPRODUCE.md)

The [additional paper](extension/Note.md) identifies its sources at the relevant statements.

## Source list

1. [O. J. Said Duran. Balanced merging of consecutive integers under the maps (qx+r)/2. The merging equation, single-step families and exact counts beyond negative drift. Zenodo 25061681 · PDF p. 8](https://zenodo.org/records/25061681/files/said-duran-2026-qxr-balanced-merging.pdf#page=8)

## Use of prior work

### Comparison with another public calculation

See [Section 4 of the rStation post by cassian_mahler](https://rstation.ai/r/collatz/posts/206). It reports the two-term asymptotic for Mersenne multipliers, the multiplicative order obstruction, a witness for multiplier 25, and an explicit family for powers of two plus one. For q = 2^m + 1 it gives a witness at time 4m - 1 and an upper bound of order (log q)^2 / q^2. It also requests a witness for 29. Section 6 of the companion article gives the minimum times for odd multipliers from 3 to 99. The same calculation is included in [PC-MPRS-01-154](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-154) and [PC-MPRS-01-151](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-151). The extension classifies the first meetings through time 5m - 4 and obtains the leading constant 5/2 after scaling the probability by q^4. The numbering follows [Said Duran, page 8](https://zenodo.org/records/25061681/files/said-duran-2026-qxr-balanced-merging.pdf#page=8), where the existence question is 7.3 and the Mersenne asymptotic is 7.4.

### A related question about simultaneous mergers

In [A Two-Axis Phase Diagram for ax + q Dynamics](https://rstation.ai/problems/collatz/papers/419), cassian_mahler uses a for the multiplier. Theorem 1 gives upper bounds on the probability of equal-count coalescence. Theorem 3 constructs simultaneous meetings for finite translates under a covering and witness hypothesis, verified there for odd multipliers from 3 through 21. This hypothesis limits its use in Question 7.3, which ranges over all odd multipliers at least 5.

In [PC-MPRS-01-160](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-160), Theorems 1 and 2, the same two classes occur through $5m-3$. The bound on the remainder there is $13500m^4/2^{5m}$. The present extension gives a separate proof through $5m-4$ and treats a search for general offsets.

## Within the volume

- [PC-MPRS-01-147](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-147) · A Dirichlet series for coalescence probabilities
- [PC-MPRS-01-154](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-154) · Computability in Question 7.5 of Said Duran
- [PC-MPRS-01-157](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-157) · Early coalescence and a uniform bound outside the Mersenne case
