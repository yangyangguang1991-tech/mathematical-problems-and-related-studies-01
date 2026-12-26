# From modular roots to the two spectra

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-194](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-194) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

We give a finite description of the local choices in the [main paper](manuscript.pdf). The definitions of $K(n)$ and $Y(n)$ are also recalled in the [equality calculation](exact.md). The question concerns the longest interval between internal drops at a fixed trace, with positive count after the second drop. See [Technau's thesis](https://web.archive.org/web/20171109080920id_/http://www.mathematik.uni-wuerzburg.de/~steuding/technau.pdf#page=9) for the waiting-time problem. A related parametrization by a modular inverse appears in [Anderson, Boca, Cobeli and Zaharescu, equation (6)](https://arxiv.org/html/2502.03243v4#S2.E6).

## Error estimate

Let $J_n$ be the set of internal jumps. For $n\ge4$ it contains 0 and 1. The parametrization in (1) of the main paper pairs a jump $m$ with $y=n/c$ for an admissible $c\ge2$ and inverse residues $r,h$ in $[1,c-1]$. In the other direction take $m=\max(0,(n-r-h)/c)$ for any such pair and pair zero with zero. This covers both sets and gives

$$
0\le y-m\le\min(n/c,2-2/c)\le A,\qquad A=2n/(n+2).
$$

Thus $J_n+A/2$ and the scaled reciprocal set are at Hausdorff distance at most $A/2$. If compact subsets of the real line have Hausdorff distance at most $\epsilon$, a gap longer than $2\epsilon$ in either set leaves a gap of at least its length minus $2\epsilon$ in the other. Indeed, the interval obtained by deleting $\epsilon$ at each end is empty in the other set, with points on both sides. The maximum gaps therefore differ by at most $2\epsilon$. Translating a set leaves all its gaps unchanged. This proves $|K(n)-nY(n)|\le A$ for $n\ge4$.

## Finite choices

Admissibility passes to divisors greater than one and to products of coprime admissible moduli. There are infinitely many admissible primes for any fixed $n$. Otherwise choose a sufficiently large even multiple $x$ of all of them. Then $x^2-nx+1>1$ has a prime factor outside that list.

At each odd prime $\ell$ choose a trace congruent to 2 to allow the prime or choose a residue outside the image of $x+x^{-1}$ to exclude it. To allow $p$ with control over $p^2$, use $n\equiv2$ or $2+p\bmod p^2$, respectively, for inclusion or exclusion of the square. In the latter case the only root modulo $p$ is 1 and substitution of $1+kp$ fails modulo $p^2$. The Chinese remainder theorem realizes any finite set of these choices at distinct primes and permits either parity.

For even traces, 2 is admissible. If 3 is admissible then so is 6 and the largest reciprocal gap is $1/6$. Otherwise the second modulus is 4 or an odd prime $p\ge5$, giving $1/4$ or $1/2-1/p$. Modulus 4 is admissible exactly when $n\equiv2\bmod4$. All these values occur infinitely often. The only additional limit is $1/2$.

For odd traces the first admissible modulus is an odd prime $p$. The second, $b$, is $p^2$ or a prime exceeding $p$. For $b\ge2p$ the top gap $1/p-1/b$ dominates all lower gaps. For $p<b<2p$ put $q=b$. The mandatory moduli up to $pq$ are $p,q,pq$. The only optional ones are $p^2$ and primes strictly between $q$ and $pq$. Indeed $p^3,q^2>pq$ and a prime factor of an admissible modulus is admissible. Below $1/(pq)$ every gap is at most $1/(pq)$, smaller than the top gap.

Start with all optional moduli present, and let $d_0$ be the maximum adjacent reciprocal gap. Deleting optional points can only increase the maximum. Every possible maximum is the difference of two consecutive retained reciprocals and is at least $d_0$. Conversely choose any pair with difference at least $d_0$ having no mandatory point strictly between its endpoints. Delete only the optional points strictly between the two. All other gaps are unchanged, so the chosen difference is the maximum. This gives the finite rule in (4).

For fixed $p$ there are finitely many possibilities with $q<2p$. Unbounded second moduli give the additional limit $1/p$. As $p$ tends to infinity all gaps are at most $1/p$, giving zero. The finite congruence choices above realize the required sequences with increasing traces. The error estimate transfers the same limits to $K(n)/n$.

## Computational scope

The [finite check](../additional/spectrum_test.py) computes jumps for $4\le n\le1000$ using modular inverses and compares the initial range through 140 with direct matrix enumeration. For the pairs $(3,5),(5,7),(7,11)$ it tests 16, 256 and 131072 subsets and finds respectively 1, 11 and 26 distinct maxima. These tests illustrate the finite rule. The proof for all pairs is the deletion argument above.
