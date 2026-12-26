# Decomposing A294912 and testing an extra divisibility condition

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-046](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-046) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

We identify the prime and composite terms of A294912. An extra factor of three in a proposed divisibility condition removes exactly the multiples of three. More generally we determine the highest admissible power of three and give logarithmic counts for each fixed value of its exponent.

## 1. The four congruences

Hilko Koning suggested in [A244628](https://oeis.org/A244628) that this is the composite part of [A294912](https://oeis.org/A294912). His separate comment in A294912 proposes the divisibility $3(2k+1)\mid 2^k+1$. We prove the first assertion and identify the exact scope of the second. All exponents in the sequence definition are integers, so take odd $N=2k+1>1$.

The four expressions required to be one modulo $N$ are

$$
2^{N-1},\qquad(2N-1)2^k,\qquad4\lceil3N/4\rceil-2,\qquad
 2^{k+1}+\lfloor N/4\rfloor\,2^{k+2}.
$$

The second congruence is $2^k\equiv-1\bmod N$ and implies the first. The third expression equals $3N-1$ when $N\equiv1\bmod4$ and $3N+1$ when $N\equiv3\bmod4$. This forces $N=4b+3$. The last expression then reduces to $-2(1+2b)=1-N$. The negative sign forces $N\equiv3\bmod8$ in this class. Indeed $k$ is odd, so at every prime divisor $p$ the order of two has two-adic valuation one. The primes three modulo four then have $(2/p)=-1$ and the others have $(2/p)=1$. There are an odd number of the former with multiplicity. Thus $(2/N)=-1$, giving the residue. See also the order argument in [PC-MPRS-01-041](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-041).

For primes, Euler's criterion gives the converse in that residue. Hence as sets

$$
\mathrm{A294912}=\mathrm{A007520}\sqcup\mathrm{A244628}.
$$

This proves the prime inclusion in A294912 and the equality proposed in A244628. In particular the criterion without the extra factor three is $k$ odd and $N\mid2^k+1$, as noted by Koning in A244628.

## 2. All powers of three

For $N$ in A294912 define

$$
J(N)=\max\{j\ge0:3^j N\mid2^k+1\}.
$$

Then

$$
J(N)=
 \begin{cases}
 0&3\mid N,\\
 1+v_3(k)&3\nmid N .
 \end{cases} \tag{1}
$$

In fact $k$ is odd, so lifting the exponent gives $v_3(2^k+1)=1+v_3(k)$. Directly, for odd $l$ prime to three one has $l\equiv\pm1\bmod6$, hence $2^l+1$ is three or six modulo nine. Each cubing increases the valuation by one since $z^2-z+1\equiv3\bmod9$ when $z\equiv-1\bmod3$. If $3\mid N$, then $k\equiv1\bmod3$, so $v_3(N)=1$ and (1) follows. Conversely $3N\mid2^k+1$ alone forces $k$ odd by reduction modulo three. Thus for all odd $N>1$,

$$
3N\mid2^k+1\quad\Longleftrightarrow\quad
 N\in\mathrm{A294912}\ \text{and}\ 3\nmid N .
$$

This accounts for the prime exception $3$ in [A007520](https://oeis.org/A007520). Among composites $J=0$ picks out precisely the members of [A376255](https://oeis.org/A376255) congruent to three modulo eight. Indeed the congruence $2^k\equiv-1\bmod N$ gives the strong condition at the odd exponent $k$. Conversely for a strong pseudoprime in this residue, $2^k\equiv\pm1\bmod N$ and divisibility by three excludes the positive sign.

## 3. A certificate

Take the second term in [Shyam Sunder Gupta's table](https://oeis.org/A376255/b376255.txt),

$$
N=186082586691=3\cdot131\cdot281\cdot617\cdot2731,\qquad
 k=5005\cdot18589669.
$$

Direct squaring gives the following residues at pairwise coprime factors.

$$
\begin{array}{r|rrrrr}
p&3&131&281&617&2731\\
e&1&65&35&77&13\\
2^e\bmod p&2&130&280&616&2730\\
5005/e&5005&77&143&65&385
\end{array}
$$

The last row is odd throughout, so $2^k\equiv-1\bmod N$. Yet $(2^k+1)\bmod3N=372165173382=2N$. For the separate verification of minimality see [PC-MPRS-01-046](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-046).

## 4. Every nonnegative exponent occurs

Fix $j\ge0$ and $b>1$. Count Carmichael members of A294912 with $J(N)=j$ at length $R$ through $R^{bR}$. For every sufficiently large odd $R$ the logarithm of the count is

$$
(b-1)R\log R+O_{j,b}(R\log\log R).
$$

Through $X$ the count at all lengths is $X^{1-o(1)}$. The estimates follow from the construction of [PC-MPRS-01-031](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-031), Section 4, included with its analytic appendices. All factors there are three modulo eight and the total length is odd, so $N$ satisfies the four congruences.

For $j=0$ use $H=W=1$ and the fixed prime $P=3$, ensuring $3\mid N$. For $j=1$ use $H=1,W=3$. Then $N\equiv P\equiv-1\bmod3$ and $3\nmid k$. For $j\ge2$ use $H=3^{j-1}$ and $W=1$. This gives $v_3(k)=j-1$ and $N\equiv1\bmod3$. Equation (1) now gives the required exponent in all cases. The unrestricted upper estimate at length $R$ is in Appendix B of the same supplement. The elementary identification and certificate are independent of those analytic estimates.
