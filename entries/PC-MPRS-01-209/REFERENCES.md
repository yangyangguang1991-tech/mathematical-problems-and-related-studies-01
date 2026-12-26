# Sources and related results

[Entry](README.md) · [Reproduction](REPRODUCE.md)

## Source list

1. [OEIS Foundation. The On-Line Encyclopedia of Integer Sequences. A001523 · Internal format](https://oeis.org/A001523/internal)
2. [cdev9. Counting unimodal compositions. Public announcement, item 1 of Open Math Agents issue 174492](https://github.com/lefttosolve2/open-math-agents/issues/174492)

## Use of prior work

### Sources for the argument

Section 2.1 of [Flórez, Ramírez and Villamizar](https://doi.org/10.1016/j.jcta.2024.105934) gives Conjecture 2.3. The bottom-row method specializes their decomposition. See [Bringmann and Mahlburg](https://arxiv.org/abs/1308.6813) for the peak convention.

[Reid's conjecture](https://oeis.org/A001523/internal) involves [A342528](https://oeis.org/A342528/internal). In the notice linked above, cdev9 (GitHub account chimeric-potato) reports two proofs of this identity. The earlier note, *First differences of weakly unimodal composition counts*, used a height decomposition and a reversible pairing. The original note appeared in the A001523 directory of the oeis-proof-notes repository at commit `d0e04e788db5eb0a6154e00251dc7b33d2296794`. A [follow-up comment](https://api.github.com/repos/lefttosolve2/open-math-agents/issues/comments/7329866908) reports verification of the first-difference identity in Lean. This report does not cover the bargraph results. Two further public proofs are [Y-Hsn's two-case bijection](https://github.com/Y-Hsn/oeis-a001523-proof/blob/7a9d08d4102c0c5ae99cf117ead579cee2f952e8/PROOF.md) and [Mark Vladimir Prizmic's stack and crank proof](https://github.com/markprizmic1-source/oeis-conjecture-proofs/blob/c547ba53e8de5496cec473c2ece86d8be5f24273/notes/top1000/a001523_stacks_reid.md). The [machine-generated relation](https://github.com/jonmaiga/sequence-machine-data/blob/f9d9deea0ab67e81865bbe0245cdafb67c799738/oeis/A342/A342528.programs.json) is additional evidence of the history of the formula.
