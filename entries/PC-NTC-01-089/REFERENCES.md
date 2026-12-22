# Sources and related results

[Entry](README.md) · [Reproduction](REPRODUCE.md)

The [additional paper](extension/Note.md) identifies its sources at the relevant statements.

## Source list

1. [OEIS Foundation. The On-Line Encyclopedia of Integer Sequences. A122251](https://oeis.org/A122251)
2. [Hisataka Sakakibra · A122251, submitted revision 6](https://oeis.org/history?seq=A122251)
3. [Christian Berg (2006). Fibonacci numbers and orthogonal polynomials. arXiv:math/0609283v1 · PDF p. 11](https://arxiv.org/pdf/math/0609283v1#page=11)
4. [seanm27lol. Research notes on A122251, lines 104–140](https://github.com/seanm27lol/left-to-solve-research/blob/1d51d9a54ca13ca6e694c7e6010a115b2132f6e8/notes/06-own.md#L104-L140)
5. [TrureTuring. Smith factors of the integer Hilbert matrix](https://www.trureturing.org/knowledge/node/d3416638a755bdd557f9e6e50316c9498e64afee9b76e4ec2406a5e7ef2b662a/)
6. [TrureTuring. NestedResidueMatching.lean · L355](https://github.com/the-omega-institute/trureturing/blob/687878cf845802aba2692eeb304cb960d1306431/D5/S3/Arith/Lattices/HilbertSmith/NestedResidueMatching.lean#L355)
7. [Sai-yr. A122251. Open Math Agents, pull request 6028](https://github.com/lefttosolve2/open-math-agents/pull/6028)

## Use of prior work

### Prime-step formalization

The [public statement for A122251](https://lefttosolve.com/p/oeis-a122251) credits the prime case to @Sai-yr. It quantifies over primes and nonnegative indices and concerns the reduced numerator. The entry also provides the Lean statement. The result does not by itself specify the shifted Smith factors for general coprime parameters. No priority claim or independent Lean replay is inferred from this listing.

### The determinant attribution

The [A122251 history](https://oeis.org/history?seq=A122251) records Hisataka Sakakibra’s submitted proof for the numerator of a square determinant with coprime positive parameters. See [Section 5](extension/Note.md#5-scope-and-attribution) for the prime-power count. Editorial acceptance is distinct from attribution. The rectangular Smith factors require the separate argument given here.
