# Exact equality for the largest gap between internal jumps

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-194](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-194) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

Write $T(n,m)$ for the number of positive integral determinant-one matrices of trace $n$ with $\lfloor(a+b)/(c+d)\rfloor=m$. A jump is internal if $T(n,m)>T(n,m+1)>0$. Write $K(n)$ for the maximum difference between consecutive internal jumps, or zero if there are fewer than two. For a modulus $c\ge2$, call $c$ admissible if $x^2-nx+1$ has a root modulo $c$. Let $Y(n)$ be the largest gap in the set formed by zero and the reciprocals of the admissible moduli. We use the [main paper](manuscript.pdf), in particular its bound

$$
\left|\frac{K(n)}n-Y(n)\right|\le\frac{2}{n+2}.
$$

## Reduction to finite lists

* For odd $n$, equality to $2/15$ requires $15\mid n$. Modulo 3 the equation $x^2+1=0$ has no solution, whereas modulo 5 it has two. Even moduli are impossible. The first admissible modulus is therefore 5. If the next one is 7, then 35 is admissible as well, so the points $0,1/35,1/7,1/5$ imply $Y(n)\le4/35$. Otherwise the next modulus $b$ is 25 or a prime at least 11, since all divisors greater than one of an admissible modulus are admissible. Now $1/5-1/b>1/b$, so $Y(n)=1/5-1/b$. The difference from $2/15$ is at least $2/255$, by comparing $b=13,17$ on opposite sides of 15. The case $b=7$ gives a larger separation. Consequently $n\le253$.
* For even $n$, equality to $1/6$ requires $6\mid n$. Then 2 is admissible and 3 is excluded. Hence $Y(n)\ge1/4$ and $n\le22$.
* For even $n$, equality to $1/4$ requires $4\mid n$. Then 4 is excluded. If 3 is admissible so is 6, and the points $0,1/6,1/3,1/2$ give $Y(n)=1/6$. Otherwise $Y(n)\ge3/10$. A separation of at least $1/20$ gives $n\le38$.

## Direct enumeration

The [enumerator](../additional/exact_test.py) takes $1\le a<n$ and $d=n-a$. For each positive divisor $c$ of $ad-1$, it sets $b=(ad-1)/c$ and increments the column given by the quotient in the definition. This computes the row directly, without a modular root test.

| Parity and ratio | Candidate traces in order | Values of $K(n)$ | Traces attaining equality |
|---|---|---|---|
| Odd, $2/15$ | 15, 45, 75, 105, 135, 165, 195, 225 | 1, 6, 5, 13, 8, 20, 11, 15 | 45 |
| Even, $1/6$ | 6, 12, 18 | 1, 3, 4 | 6 |
| Even, $1/4$ | 4, 8, 12, 16, 20, 24, 28, 32, 36 | 1, 1, 3, 3, 3, 9, 5, 5, 13 | 4, 12 |

For example, the internal jumps at trace 45 are $0,1,2,8$, giving $K(45)=6$.

## Densities for the other isolated even values

Let $p\ge5$ be prime and $t_p=1/2-1/p$. The even spectrum in the main paper shows that $t_p$ is isolated. For all sufficiently large even $n$, equality $K(n)/n=t_p$ therefore requires that $p$ be the second admissible modulus. The reduced denominator $2p$ forces $p\mid n$, so modulo $p$ the equation becomes $x^2=-1$. If $p\equiv3\pmod4$ the density is zero. If $p\equiv1\pmod4$, the roots are negatives and inverses of each other, with positive representatives summing to $p$. The representative pair modulo 2 is $(1,1)$. Thus the jumps for 2 and $p$ occur at $n/2-1$ and $n/p-1$, respectively. Their difference is $nt_p$. All other gaps are bounded by $n/p<nt_p$.

For $p$ to be second we must exclude 4 and all smaller odd primes. For even $n$, excluding 4 is equivalent to $4\mid n$. At an odd prime $\ell$ the possible traces are $x+x^{-1}$ for $x$ nonzero modulo $\ell$. Inversion fixes exactly two such residues, so the admissible fraction is $w_\ell=(\ell+1)/(2\ell)$. The Chinese remainder theorem now gives the density within the even integers, for $p\equiv1\pmod4$, as

$$
\frac{1}{2p}\prod_{\substack{3\le\ell<p\\ \ell\ {\rm prime}}}(1-w_\ell).
$$

For the density among all positive integers of this set of even traces, divide by two.
