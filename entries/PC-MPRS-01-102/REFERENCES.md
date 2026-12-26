# Sources and related results

[Entry](README.md) · [Reproduction](REPRODUCE.md)

## Source list

1. [Ralf Fröberg and Boris Shapiro (2013). Vandermonde varieties and relations among Schur polynomials. arXiv:1302.1298 · PDF p. 13](https://arxiv.org/pdf/1302.1298#page=13)
2. [R. Fröberg and B. Shapiro. On Vandermonde varieties. Mathematica Scandinavica 119 (2016), 73–91. Problem 7 · PDF p. 18](https://journals.msp.org/mscand/article/download/348/347/379#page=18)

## Use of prior work

### Four and five terms

[Fröberg and Shapiro, Problem 7](https://journals.msp.org/mscand/article/download/348/347/379#page=18) asks for a bound in terms of the order. The distinction between finiteness of each zero set and a uniform bound is essential. The coprimality step follows the method of [Chonev, Ouaknine and Worrell, Proposition 5](https://drops.dagstuhl.de/storage/00lipics/lipics-vol055-icalp2016/LIPIcs.ICALP.2016.100/LIPIcs.ICALP.2016.100.pdf#page=5). The planar argument uses [Bernshtein](https://doi.org/10.1007/BF01075595) and [Esterov and Gusev, Theorem 2](https://arxiv.org/pdf/1211.6763#page=3). The general algebraic result cites the [complex Schanuel inequality](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/Schanuel.lean). [Sutherland's report](https://math.mit.edu/~drew/schanuel/) describes the successful checks for the challenge and an incomplete supplementary replay of the whole build. The specialization, projection and reflection proof here have no corresponding formal check.

### Recurrence comparison for the seven zeros

[Hagedorn’s journal abstract](https://mathreports.ca/article/zeros-of-a-real-linear-recurrence-of-degree-ngeq-4/) expressly requires simple real nondegenerate characteristic roots. [Rajaei, Theorems 9 and 10](https://arxiv.org/pdf/2612.23443#page=10) treats sharpness for real roots. In the four-term example the characteristic roots are algebraic with distinct moduli. They need not be real. The seven-zero result includes an exclusion on the entire real axis and asserts no record for the broader class.

### Fixed imaginary frequencies

The refinement of Theorem B uses the classical Sylvester determinant. See [P. E. Frenkel and G. Zábrádi, equation (3)](https://arxiv.org/pdf/1712.01054#page=2) for the shifted rows. The column count in Section 3 uses the two blocks in opposite frequency order. It bounds possible real exponents after specialization. The table gives upper bounds and carries no claim of optimality or priority.

## Within the volume

Links to other entries use the v1.0.0 tag. See the [local texts](README.md) for this entry.

- [PC-MPRS-01-096](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-096) · A boundedness threshold between orders four and five · Related study
- [PC-MPRS-01-123](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-123) · Real roots and total multiplicity on a fixed lattice support · Related study
