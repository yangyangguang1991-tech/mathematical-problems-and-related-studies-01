# The next two extrema for distinct cycle lengths

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-241](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-241) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

Use the notation of the [main paper](manuscript.pdf). The [integer calculation](../support/set-01/rank.py) and its [endpoint values](../support/set-01/rank.json) accompany the proof.

**Proposition.** If $0\le s\le1$ and $n\ge31$ is an integer other than $31,35,36$, then

$$
0<F_{36}(s)<F_{42}(s)\le F_n(s)\le F_{41}(s)<\min\{F_{31}(s),F_{35}(s)\}.
$$

The lower equality holds only at 42, the upper equality only at 41. Thus 42 and 41 also minimize and maximize the normalized decrement over $n\ge37$, independently of $s$.

## Tail estimate

Since $e^{3/2}<4.5$, the majorant from the main paper gives $\|R\|_1<4.5$ and $M_n(R)\le4.5U$, where $M_n(V)=\sum_{j\le n}j|V_j|$ and $U=\log n+2$. The finite calculation bounds $n^2|R_n|$ by 5 for $256\le n\le511$.

Inductively suppose $j^2|R_j|\le11$ for $256\le j<n$ with $n\ge512$. In

$$
 n^2R_n=\sum_{j<n}n(n-j)D_{n-j}R_j,
$$

the multiplier at $j\le n/2$ differs from $-2\mathbf1_{j\equiv n\bmod2}$ by at most $(4j+44)/n$. This part has absolute value at most $9+(18U+198)/n$. The part with $j>n/2$ has absolute value at most $44U/n$ by the induction hypothesis. Their sum is bounded by $9+(62U+198)/n$, which is less than 11 at 512 and decreases. This proves the induction for all indices.

Completing the parity sum now costs at most $22\sum_{j>n/2}j^{-2}\le44/n$. For odd $n$ the last inequality follows by integrating the convex function $x^{-2}$ on unit intervals centered at the summation indices. Hence

$$
\left|n^2R_n+2\sum_{j\equiv n\bmod2}R_j\right|\le(62U+242)/n.
$$

Combining consecutive indices as in the paper, the rescaling of the second main term costs at most $27/n$. For $n\ge15000$ this yields

$$
|n^2\Delta_n-e^{-\gamma}|\le\frac{2.01(62U+242)+27}{n}<0.134.
$$

The bound decreases and $U(15000)<12$. Using $0.56<e^{-\gamma}<0.562$ and $(1-s/n)^2\ge(14999/15000)^2$ gives $0.42<F_n(s)<0.696$.

## Finite range

Multiply the first 15,000 factors of the generating function, truncating after degree 15,000. Round each coefficient increment upward in units of $10^{-26}$. The maximum error in these units after step $j$ satisfies $E_0=0$ and $E_j\le(1+1/j)E_{j-1}+1$, so $E_j\le j(j+1)$. Since every error is nonnegative, the same upper bound applies to the absolute error of a difference of adjacent coefficients.

For the comparison indices use exact fractions through degree 42 from the logarithmic derivative

$$
 nq_n=\sum_{k=1}^n q_{n-k}\sum_{jr=k}\frac{(-1)^{r-1}}{j^{r-1}}.
$$

The program checks the propositions at $s=0,1$ through $n=15000$, including $F_{42}(s)<0.42<0.696<F_{41}(s)$. Each remaining comparison is between positive functions whose ratio is a constant times the square of $(i-s)/(j-s)$. Its derivative has constant sign for distinct indices $i,j$. Endpoint comparisons therefore suffice, including in the tail. In particular,

$$
 F_{42}(0)=\frac{141780677761237098989}{1833694076064090240000},
\qquad F_{41}(0)=\frac{6148489519111583837}{8272304102544768000}.
$$
