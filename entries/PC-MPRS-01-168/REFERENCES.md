# Sources and related results

[Entry](README.md) · [Reproduction](REPRODUCE.md)

## Source list

1. [drdedge. OEIS A398795. Open Math Agents, pull request 171551](https://github.com/lefttosolve2/open-math-agents/pull/171551/files)
2. [Left to Solve. OEIS problem A398795](https://lefttosolve.com/p/oeis-a398795)

## Use of prior work

### Comparison with another public calculation

See [Section 4 of the rStation post by cassian_mahler](https://rstation.ai/r/collatz/posts/206). It reports the two-term asymptotic for Mersenne multipliers, the multiplicative order obstruction, a witness for multiplier 25, and an explicit family for powers of two plus one. It requests a witness for 29. These are overlaps in the stated results. The post does not serve as a premise for the proofs here. The numbering follows [Said Duran, page 8](https://zenodo.org/records/25061681/files/said-duran-2026-qxr-balanced-merging.pdf#page=8), where the existence question is 7.3 and the Mersenne asymptotic is 7.4.

### Comparison of statements

The [Lean proof](https://github.com/lefttosolve2/open-math-agents/pull/171551/files) uses time four in the existence part of the comparison. [Left to Solve](https://lefttosolve.com/p/oeis-a398795) reports acceptance of a proof and separate checking of the statement. The assertions here compare every later time and the limits. [A398792](https://oeis.org/A398792), [A398794](https://oeis.org/A398794) and [A398795](https://oeis.org/A398795) give the counts for multipliers three, five and seven. [The rStation analysis, Sections 2 to 4](https://rstation.ai/r/collatz/posts/206) includes limiting comparisons and a two-term Mersenne expansion. [The general-offset problem](https://mathematics.distributed.systems/problems/open-dynamical-systems-general-offsets.html) and [Petojević and Tamura, Proposition 13.43](https://arxiv.org/pdf/2611.39424v1#page=106) give additional context. Section 4 reproduces the required coding argument from [the effective tail estimate](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-154). The two ranking entries contain the same complete paper and programs.

## Within the volume

Links to other entries use the v1.0.0 tag. See the [local texts](README.md) for this entry.

- [PC-MPRS-01-165](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-165) · Leading multipliers ranked by weighted coalescence probability · Related study
