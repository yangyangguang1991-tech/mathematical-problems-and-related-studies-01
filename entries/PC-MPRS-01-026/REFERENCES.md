# Sources and related results

[Entry](README.md) · [Reproduction](REPRODUCE.md)

## Source list

1. [OEIS Foundation. The On-Line Encyclopedia of Integer Sequences. A205531 · Internal format](https://oeis.org/A205531/internal)
2. [OEIS Foundation. The On-Line Encyclopedia of Integer Sequences. A205535 · Internal format](https://oeis.org/A205535/internal)
3. [M. Vavak. Composite witness for A205531. Open Math Agents, source commit](https://github.com/lefttosolve2/open-math-agents/commit/8be04d76c17de92fbc38a1de22615b309bd8d060)
4. [M. Vavak. Submission for A205531. Open Math Agents, pull request 289158](https://github.com/lefttosolve2/open-math-agents/pull/289158)
5. [Left to Solve. OEIS problem A205531](https://lefttosolve.com/p/oeis-a205531)
6. [litangking et al. (2026). Primes at Which Records of OEIS A205531 and A205535 Occur: A Formally Verified Lean 4 Proof of Hasler's Shift Conjecture. doi:10.5281/zenodo.24771318](https://doi.org/10.5281/zenodo.24771318)

## Use of prior work

### Identity of the source and scope of the count

The submitted [pull request](https://github.com/lefttosolve2/open-math-agents/pull/289158) is by Michal Vavak. Its [file changes](https://github.com/lefttosolve2/open-math-agents/pull/289158/files) give the 296-digit composite and a 294-digit parameter. The head revision is [8be04d7](https://github.com/lefttosolve2/open-math-agents/commit/8be04d76c17de92fbc38a1de22615b309bd8d060). The [merge revision](https://github.com/lefttosolve2/open-math-agents/commit/6bdd75fce1e687af7f06c6af55e877f53ddcf53a) is different. The Git blob identifier reproduced from the submitted patch is `d18dc09b9c4d90897a73325748cf6a0e338b01fa`. Both integers match the [local data](code/transition/witness.json) digit for digit. This checks the origin of the witness. It is not a replay of the Lean proof.

The [A205531 comment](https://oeis.org/A205531) concerns an existence criterion. The [A205535 program](https://oeis.org/A205535/internal) specifies the pair of signs and the output when there are no solutions. The [record-prime work of litangking and coauthors](https://doi.org/10.5281/zenodo.24771318) deals with A205532 and the sequence of successive records. No priority for the modulus or for a composite witness is claimed here.

## Within the volume

Links to other entries use the v1.0.0 tag. See the [local texts](README.md) for this entry.

- [PC-MPRS-01-014](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-014) · A composite witness and a lower bound on the least parameter for A205535 · Related study
