# Sources and related results

[Entry](README.md) · [Reproduction](REPRODUCE.md)

## Source list

1. [O. J. Said Duran. Balanced merging of consecutive integers under the maps (qx+r)/2. The merging equation, single-step families and exact counts beyond negative drift. Zenodo 25061681 · PDF p. 8](https://zenodo.org/records/25061681/files/said-duran-2026-qxr-balanced-merging.pdf#page=8)

## Use of prior work

### Comparison with another public calculation

See [Section 4 of the rStation post by cassian_mahler](https://rstation.ai/r/collatz/posts/206). It reports the two-term asymptotic for Mersenne multipliers, the multiplicative order obstruction, a witness for multiplier 25, and an explicit family for powers of two plus one. It requests a witness for 29. These are overlaps in the stated results. The post does not serve as a premise for the proofs here. The numbering follows [Said Duran, page 8](https://zenodo.org/records/25061681/files/said-duran-2026-qxr-balanced-merging.pdf#page=8), where the existence question is 7.3 and the Mersenne asymptotic is 7.4.

### Inputs and scope of comparison

[Said Duran, page 8](https://zenodo.org/records/25061681/files/said-duran-2026-qxr-balanced-merging.pdf#page=8) lists the merger at 21. The all-multiplier existence question is 7.3 and the Mersenne expansion is 7.4. [The rStation analysis, Section 4](https://rstation.ai/r/collatz/posts/206) also gives the leading Mersenne contributions. The classifications and estimates in this entry have the specific ranges in the attached papers. No priority for an individual witness or for a general family of signed-digit problems is claimed.

The two-logarithm estimate uses [Michel Laurent, Corollary 2 and Table 1](https://www.impan.pl/shop/en/publication/transaction/download/product/82485#page=4) at degree two and parameter 20. For comparison see [Darsana, Nair and Rout on perfect powers with few digits](https://arxiv.org/abs/2610.08310) for statements with other hypotheses. The restrictions on possible infinite sequences use [Schlickewei's theorem as presented by Evertse](https://pub.math.leidenuniv.nl/~evertsejh/dio2011-padicsubspace.pdf#page=1).

The two conditional arguments use [the moving binary form bound](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L188-L197) or [the bounded-degree truncated height inequality](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L252-L266). [The scope description](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/docs/383.md) and [the MIT report](https://math.mit.edu/~drew/vojta/) identify what was formally checked. The report records successful checks at its stated revision and expressly separates those checks from interpretation of the written theorem. Neither conditional inference supplies a complete list beyond the finite bound.

The argument for the time with at least three odd steps is included from [the even-step bound](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-149). The error count uses [the effective tail argument](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-154). The square classification is shared with [the two regions paper](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-177).

### Individual solutions

[F. Beukers, On the generalized Ramanujan-Nagell equation I, Table I, page 408](https://matwbn.icm.edu.pl/ksiazki/aa/aa38/aa3844.pdf#page=11) lists the relevant pairs for the fixed differences 41, 33, 217, 945, -7 and -23. Each exceptional row reduces to two solutions for the same difference. The classification varies that difference under simultaneous restrictions on the exponents. There is no priority claim for the individual pairs.

### The four-term inequality and its scope

The finiteness proof in Section 10 of the upper-region paper uses the [higher abc theorem of OpenAI](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/ComparatorChallenges/SharpHigherABC.lean). See [the precise declarations and definitions](https://math.mit.edu/~drew/abc/logs/SharpHigherABC.lean) and [Andrew Sutherland's verification report](https://math.mit.edu/~drew/abc/#SharpHigherABC). The checks in that report apply to the external theorem at the specified revision. They do not certify this paper or its interpretation of those definitions.

For the specialization take two copies of the rational field, degree bound one, n equal to three, epsilon equal to one half and cost parameter one. The four coordinates are primitive. The polynomial in the first three coordinates is fixed in advance. The weight argument proves eventual avoidance for every such nonzero homogeneous polynomial. The two uniform estimates in Section 10A give alternative routes and are not needed in Section 10.

## Within the volume

Links to other entries use the v1.0.0 tag. See the [local texts](README.md) for this entry.

- [PC-MPRS-01-147](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-147) · A Dirichlet series for coalescence probabilities · Related study
- [PC-MPRS-01-177](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-177) · Two regions for a square equation with two exponents · Related study
- [PC-MPRS-01-165](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-165) · Leading multipliers ranked by weighted coalescence probability
- [PC-MPRS-01-168](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-168) · Ordering coalescence probabilities on dyadic intervals
