# Sources and related results

[Entry](README.md) · [Reproduction](REPRODUCE.md)

## Source list

1. [OEIS Foundation. The On-Line Encyclopedia of Integer Sequences. A376465 · Internal format](https://oeis.org/A376465/internal)
2. [Genbox. OEIS A376465. Open Math Agents, pull request 55711](https://github.com/lefttosolve2/open-math-agents/pull/55711/files)
3. [OEIS Foundation. The On-Line Encyclopedia of Integer Sequences. A376465 · Table of indexed values](https://oeis.org/A376465/b376465.txt)

## Use of prior work

### Two assertions about the same sequence

See Bala's [A376465](https://oeis.org/A376465), [A376463](https://oeis.org/A376463) and the [kernel](https://oeis.org/A108625). [Lien-Hung Su](https://doi.org/10.5281/zenodo.23980342) treats the unshifted assertion and gives a shifted counterexample. [Wentao Li's project](https://github.com/VictorLiwentao/fc-palomar-proofs/tree/91184b57cd62e2c45671e19c855e112127da2991/FCPalomar/OeisA376465) gives a separate proof of the first assertion and the same counterexample to the second. See also [contribution 55711](https://github.com/lefttosolve2/open-math-agents/pull/55711). The [chronology](https://aiproofwatch.com/problems/bala-a376465-prime-power-towers) distinguishes the sources. These links supply attribution. The proof of the exact order in this paper uses only the displayed identities and Lucas' theorem.

### Location of the earlier counterexample

In [Su's paper](https://doi.org/10.5281/zenodo.23980342), Theorem 4.1 supplies the unshifted result for A376465 and both congruences for the companion A376463, all modulo p^(3r) for primes p at least 5. The calculation on pp. 5–6 gives the shifted counterexample with difference 103 modulo 125.

### The digit argument

[Amita Malik and Armin Straub, Divisibility properties of sporadic Apéry-like numbers, Lemma 3.3](https://arminstraub.com/downloads/pub/lucascongruences.pdf#page=7) illustrate the summation of a Lucas congruence in three variables. Section 5 proves the required factorization directly and treats the extra weight in W and the borrow in the first-height difference separately.
