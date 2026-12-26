# Residue classes and the composite terms of A175865

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-028](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-028) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

R. J. Mathar asked whether any composite term of A175865 lies outside the residues three and five modulo eight. We give a negative answer from the order argument of Pomerance, Selfridge and Wagstaff and identify the relevant intersections of the OEIS sequences.

## The answer to the sequence question

Take odd integers $N>1$ so that the exponents are integers. Write $k=(N-1)/2$. We regard the OEIS sequences below as sets. The conditions in [A175865](https://oeis.org/A175865) are

$$
2^{N-1}\equiv1,\qquad 2^{(3N-1)/2}-2^k+1\equiv0\pmod N.
$$

Since $(3N-1)/2=N+k$, the first congruence turns the second into

$$
2^k\equiv-1\pmod N. \tag{1}
$$

Squaring (1) gives the first congruence back. Let $S$ denote the integers congruent to three or five modulo eight. We have the disjoint decompositions

$$
\mathrm{A175865}=\mathrm{A003629}\sqcup\mathrm{A356638}
 =\mathrm{A003629}\sqcup\mathrm{A244626}\sqcup\mathrm{A244628}
$$

and the more precise intersection identities

$$
\mathrm{A356638}=\mathrm{A001262}\cap S=\mathrm{A047713}\cap S.
$$

Thus there are no composite terms in the other residues, answering Mathar's question in A175865.

## Orders and multiplicities

For primes, (1) is equivalent to membership in $S$ by Euler's criterion and the supplementary law for two. These primes are [A003629](https://oeis.org/A003629). Composite solutions of (1) are [A356638](https://oeis.org/A356638). Put $N-1=2^s u$ with $u$ odd. Equation (1) gives the negative sign at exponent $2^{s-1}u$ in the definition of a strong pseudoprime to base two, [A001262](https://oeis.org/A001262).

By [Pomerance, Selfridge and Wagstaff, Theorem 3, p. 1009](https://math.dartmouth.edu/~carlp/PDF/paper25.pdf#page=7), every such strong pseudoprime is an Euler–Jacobi pseudoprime to base two, [A047713](https://oeis.org/A047713). Consequently (1) forces $(2/N)=-1$ and $N\in S$. Conversely any member of A047713 in $S$ satisfies (1), proving the intersection identities. The two composite classes are [A244626](https://oeis.org/A244626) for five and [A244628](https://oeis.org/A244628) for three modulo eight.

Here is the order argument in full. Take a strong pseudoprime to base $a$. If $a^u\equiv1\bmod N$, every prime divisor sees odd order, so $(a/N)=1$ and $a^k\equiv1$. Otherwise $a^{2^{j-1}u}\equiv-1\bmod N$ for some $1\le j\le s$. At every prime $p\mid N$ we have $v_2(\operatorname{ord}_p(a))=j$, so $v_2(p-1)\ge j$. Euler's criterion gives $(a/p)=-1$ exactly at equality. If there are $b$ such factors counted with multiplicity, multiplying modulo $2^{j+1}$ gives

$$
N\equiv(1+2^j)^b\equiv1+b2^j\pmod{2^{j+1}}.
$$

Hence $b$ is odd exactly when $j=s$. Then and only then is $a^k\equiv-1$, and otherwise $a^k\equiv1$. This proves the Jacobi congruence with no squarefreeness assumption. The cited paper also records independent work of Atkin and Larson on Theorem 3.

## The inclusions in A244626

Both A244626 and A244628 lie in [A020230](https://oeis.org/A020230), the strong pseudoprimes to base four. For $s=1$ we get $4^u\equiv1$ from (1), and for $s=2$ we get $4^u\equiv-1$. Each of these two disjoint sequences is a proper subset of all four sets mentioned in A244626, since $3277=29\cdot113$ and $476971=11\cdot131\cdot331$ satisfy (1) in opposite classes by direct powering. The intersection statement for base two does not extend unchanged to base four. Indeed $341=11\cdot31$ belongs to $S$ and $4^{85}\equiv1\bmod341$, but $2^{170}\equiv1\bmod341$.

The four congruences of A294912 select the residue three from A175865, as shown in [PC-MPRS-01-028](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-028). The results here are consequences of the cited classical arguments.
