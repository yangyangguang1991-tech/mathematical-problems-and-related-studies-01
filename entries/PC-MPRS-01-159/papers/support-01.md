# Finite and probabilistic tests for counted coalescence

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-159](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-159) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

[Proof source](manuscript.tex) · [Computational checks](../REPRODUCE.md)

This companion gives the certificate and its use. Appendix B of the main paper contains the proofs. It allows negative remainders and includes the law for typical translations.

## Data and test

Fix coprime $L,m\ge2$, $m^{L-1}<L^L$, $r_0=0$ and $r_j\equiv-mj\pmod L$. On residue $j$ use $F(x)=(m^{[j\ne0]}x+r_j)/L$. In a counted merger both the endpoint and the number of nonzero branches agree at the same time. Write $R=\max_j|r_j|$ and take $d$ to be the largest divisor of $\gcd((L-1)r_1,r_j-r_1\ (1\le j<L))$ coprime to $Lm$.

1. List the positive multiples of $d$ through $C_0=R(L+1)/(L^2-m)$.
2. Look for a multiple $u$ of $d$ with $C_0<u\le R/m$, $L\nmid u$, $r_u=-mu$ and $r_{-u}=mu$. Reduce all subscripts modulo $L$.
3. If such a $u$ exists, choose a nonzero residue $j$ with $r_{mj}\ne m r_j$. Divide $(r_{mj}-m r_j)/L$ by $L$ repeatedly while divisible, obtaining $E$. Add $|(E-r_{-E/m})/L|$ if positive and absent. The subscript uses the inverse of $m$ modulo $L$.
4. Supply a finite merging word for each listed offset. The words can be sought by enumerating prefixes of increasing length. A failure to find a word within a given length is inconclusive.

One extra test covers all blocked magnitudes because they enter the same state with count gap one and affine difference zero. The prescribed simultaneous nonzero step and the subsequent descent connect this state to the extra test. A merger word from an arbitrary blocked starting offset need not begin with that prescribed step.

## Consequences

The test succeeds if and only if every multiple of $d$ admits a counted merger. This is equivalent to almost sure simultaneous eventual counted coalescence with all those translates of one Haar input. For the first merger time $A_c$ write $f_n(c)=\Pr(A_c>n)$. Then $f_n(c)\ll_r\min(1,\sqrt{\log(2+|c|)/n})$.

With $t=\log H/(\log L-(1-1/L)\log m)$, Appendix B also proposes the approximation

$$
 f_n(c)\ \approx\
 \begin{cases}
 1 & n\le t,\\
 (2/\pi)\arcsin\sqrt{t/n} & n>t .
 \end{cases}
$$

For each fixed relative tolerance the same exceptional set works for all positive $n$. Among the nonzero multiples of $d$ of magnitude at most $H$ its size is $O(H^{1-\delta})$ for some $\delta>0$ depending on the tolerance and table. The result concerns the Haar input. It gives no termination theorem for every positive integer.

## Sources

[Petojevic and Tamura, Section 13](https://arxiv.org/pdf/2611.39424v1#page=102) give the original finite reduction. See [Ladin on canonical representatives](https://doi.org/10.5281/zenodo.25026969) and [Leen on moving binary offsets](https://zenodo.org/records/23268753/files/collatz-synchronization-geometry.pdf#page=23) for overlapping rate results. The general signed argument and the change of time scale are detailed in the local paper.
