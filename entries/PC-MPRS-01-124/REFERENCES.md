# Sources and related results

[Entry](README.md) · [Reproduction](REPRODUCE.md)

## Source list

1. [Ralf Fröberg and Boris Shapiro (2013). Vandermonde varieties and relations among Schur polynomials. arXiv:1302.1298 · PDF p. 13](https://arxiv.org/pdf/1302.1298#page=13)
2. [R. Fröberg and B. Shapiro. On Vandermonde varieties. Mathematica Scandinavica 119 (2016), 73–91. Problem 7 · PDF p. 18](https://journals.msp.org/mscand/article/download/348/347/379#page=18)

## Use of prior work

### Uniform boundedness for constant-coefficient equations

[Shapiro, Problem 3 and Conjecture 4](https://staff.math.su.se/shapiro/Articles/RealRoots.pdf#page=2) ask for a bound depending only on the order of the equation. The count there concerns distinct real zeros. The construction here has distinct real parts and only simple characteristic roots, so the five-term example already disproves the conjecture. The additional hypotheses of Shapiro’s Theorem 7 restrict the set of zeros under consideration.

### Enclosed papers

The version links below identify the intended first release. The copies included here can be read offline.

- [PC-MPRS-01-102](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-102) · Arithmetic boundaries for four and five terms · [Local copy](papers/related-102.pdf)

### Four and five terms

[Fröberg and Shapiro, Problem 7](https://journals.msp.org/mscand/article/download/348/347/379#page=18) asks for a bound in terms of the order. The distinction between finiteness of each zero set and a uniform bound is essential. The coprimality step follows the method of [Chonev, Ouaknine and Worrell, Proposition 5](https://drops.dagstuhl.de/storage/00lipics/lipics-vol055-icalp2016/LIPIcs.ICALP.2016.100/LIPIcs.ICALP.2016.100.pdf#page=5). The planar argument uses [Bernshtein](https://doi.org/10.1007/BF01075595) and [Esterov and Gusev, Theorem 2](https://arxiv.org/pdf/1211.6763#page=3). The general algebraic result cites the [complex Schanuel inequality](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/Schanuel.lean). [Sutherland's report](https://math.mit.edu/~drew/schanuel/) describes the successful checks for the challenge and an incomplete supplementary replay of the whole build. The specialization, projection and reflection proof here have no corresponding formal check.

### Status of the opposite assertion

[Novikov and Shapiro, Theorem 2](https://staff.math.su.se/shapiro/Articles/RealZerosExpSums.pdf#page=2) proposes a bound even after solutions with infinitely many real zeros are removed. [Shapiro's publication list](https://staff.math.su.se/shapiro/MainPubLatex.pdf#page=6) places that manuscript among unfinished projects. The counterexamples have only finitely many real zeros for each parameter and contradict precisely the uniformity assertion. The [separate note on real zeros](https://staff.math.su.se/shapiro/Articles/RealRoots.pdf) discusses further restrictions.

### Recurrence comparison for the seven zeros

[Hagedorn’s journal abstract](https://mathreports.ca/article/zeros-of-a-real-linear-recurrence-of-degree-ngeq-4/) expressly requires simple real nondegenerate characteristic roots. [Rajaei, Theorems 9 and 10](https://arxiv.org/pdf/2612.23443#page=10) treats sharpness for real roots. In the four-term example the characteristic roots are algebraic with distinct moduli. They need not be real. The seven-zero result includes an exclusion on the entire real axis and asserts no record for the broader class.

### Fixed imaginary frequencies

The refinement of Theorem B uses the classical Sylvester determinant. See [P. E. Frenkel and G. Zábrádi, equation (3)](https://arxiv.org/pdf/1712.01054#page=2) for the shifted rows. The column count in Section 3 uses the two blocks in opposite frequency order. It bounds possible real exponents after specialization. The table gives upper bounds and carries no claim of optimality or priority.

## Within the volume

Links to other entries use the v1.0.0 tag. See the [local texts](README.md) for this entry.

- [PC-MPRS-01-096](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-096) · A boundedness threshold between orders four and five · Related study
- [PC-MPRS-01-097](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-097) · Reflection factors and real zeros of five-term exponential sums · Related study
- [PC-MPRS-01-098](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-098) · A five-term complex exponential sum with seven simple real zeros · Related study
- [PC-MPRS-01-123](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-123) · Real roots and total multiplicity on a fixed lattice support · Related study
- [PC-MPRS-01-125](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-125) · Reflection factors of five-term complex exponential sums · Related study
