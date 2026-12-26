# Last nonzero digits of the ordinary integers in any base

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-066](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-066) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

Let $D_B(n)$ be the last nonzero digit of the positive integer $n$ in base $B\ge3$.
Write $P_B(L)$ for the number of distinct factors of length $L$ in
$D_B(1)D_B(2)\cdots$. Set $A=B^j$ for an integer $j\ge0$.

| Length | Number of factors |
| --- | --- |
| $A\le L\le 2A$ | $(2B-4)L+(3-B)A$ |
| $2A\le L\le 3A$ | $(B-1)L+(B-3)A$ |
| $3A\le L\le BA$ | $(B-2)L+BA$ |

Every factor has a positive natural frequency. The frequencies at length $L$ are equal if and only if $L$ is a power of $B$. For $B=2$ the word is constant, so every length gives a single factor.

## Proof

The template is $1,2,\ldots,B-1,?$, with the holes filled by the word itself because $D_B(Bn)=D_B(n)$. Each letter has frequency $\sum_{i\ge0}B^{-i-1}=1/(B-1)$. The tail from $i=J$ is supported on multiples of $B^J$.

There are $B-2$ fixed adjacent pairs. The two sets of pairs touching a hole each have $B-1$ elements. Their unique common pair is $(B-1,1)$, and neither set meets the fixed pairs. Consequently $P_B(0)=1$, $P_B(1)=B-1$ and $P_B(2)=3B-5$. A fixed pair has frequency $1/B$. A pair arising from just one side of a hole has frequency $1/(B(B-1))$, so length two fails the equality test even for $B=3$.

For $L\ge3$ two distinct residues of a starting position modulo $B$ cannot give the same factor. Among the first three positions there is one fixed in both copies, where the two letters disagree. Write $L=Bt+s$ with $0\le s<B$. The window contains $t$ holes for $B-s$ of the starting residues and $t+1$ holes for the other $s$. Sliding by $B$ advances the filling by one letter. This gives

$$
P_B(L)=(B-s)P_B(t)+sP_B(t+1).
$$

Each filling factor thus lifts in each applicable residue with its frequency divided by $B$. This proves existence and positivity by induction, starting with frequency one for the empty factor. For $3\le L\le B$ the recurrence gives $(B-2)L+B$. The table now follows by linear interpolation between consecutive multiples of $B$, since $P_B(Bt)=B P_B(t)$ for positive $t$. All slopes are positive. When $s>0$, the two counts $P_B(t)$ and $P_B(t+1)$ differ while all starting residues have mass $1/B$. The factors therefore cannot all have equal frequencies. When $s=0$ the equality condition reduces to that at $t$. The two initial cases finish the proof.

## Relation to earlier work

The argument specializes the one-hole recurrence in the proof of Theorem 5 of [Cassaigne and Karhumäki](https://doi.org/10.1006/eujc.1996.0110), in particular Lemma 5 and equations (6) and (8) of the journal version. Here three letters already determine the starting residue. The case $B=3$ gives $2L$, also covered after relabeling by [Fici and Shallit, Theorem 9](https://arxiv.org/pdf/2112.12125#page=12). The decimal inner sequence is [OEIS A065881](https://oeis.org/A065881). The outer template of length 500 is specific to the decimal sum in the [main paper](manuscript.pdf).
