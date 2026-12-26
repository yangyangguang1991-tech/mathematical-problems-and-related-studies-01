# Simultaneous Fermat-Frobenius conditions with invertible square differences

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-044](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-044) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

We count ordered lists of parameters with pairwise invertible differences of squares for a family of quadratic congruences on any Carmichael modulus coprime to thirty. The count includes primes dividing twice the shift plus one. We prove simultaneous existence for every finite list of positive shifts and lengths.

## 1. Statement

Fix positive integers $c,t$, put $h=c(c+1)$ and take $N$ Carmichael with $(N,30)=1$. For each $x\bmod N$ impose

$$
(x^3-x,N)=1,\quad \left(\frac{x^2-4}{N}\right)=-1,\quad
 (2x)^{N-1}\equiv1\bmod N,\quad (L+cx)^{N+1}=1+hx^2 .
$$

The last identity is in $(\mathbb Z/N\mathbb Z)[L]/(L^2-xL+1)$. For ordered $t$-tuples require $(x_i^2-x_j^2,N)=1$ whenever $i\ne j$. The case $c=1,t=2$ uses the four power congruences displayed under Double Fermat+Frobenius Test on [Paul Underwood's profile](https://t5k.org/bios/page.php?id=181), with the respective quotient for each parameter. The last line there ends with a conjunction. We impose exactly the displayed equations.

## 2. Local counts

Fix a prime $p\mid N$. Put $e_p=(N-p)/(p-1)$, $u_p=(e_p,p+1)$ and $k=\omega(N)$. Korselt's criterion guarantees integrality, squarefreeness and the Fermat equation for every unit $x$. The discriminant is nonzero modulo $p$. If the quadratic splits, write $z=L+cx$, $z'=L'+cx$ for the two shifted roots. They are distinct with product $1+hx^2$. The power condition forces $z^2=zz'=(z')^2$ since both are in $\mathbb F_p$. This would imply $z=z'=0$, a contradiction. Thus every quadratic must be irreducible. In particular the Jacobi condition requires $k$ odd.

In the nonsplit case $z'=z^p$ and $z\ne0$. Let $U_p$ be the cyclic group of order $p+1$ of norm-one elements in $\mathbb F_{p^2}^\times$. Then $w=z^p/z\in U_p$ and

$$
z^{N+1}=z^{p+1}w^{e_p},\qquad z^{p+1}=1+hx^2,
$$

so the power condition is exactly $w^{u_p}=1$. Let $s_p$ count the admissible distinct local squares $x^2$.

**Regular case.** Suppose $p\nmid2c+1$. Then $w\ne\pm1$ since $z\ne z^p$ and $z+z^p=(2c+1)x\ne0$. Its trace satisfies

$$
T=w+w^{-1}=\frac{(2c+1)^2x^2}{1+hx^2}-2,\qquad
 B(T)=2h+1-hT,\qquad x^2=Y(T)=\frac{T+2}{B(T)}.
$$

Enumerate the inverse pairs $w,w^{-1}$ of order dividing $u_p$ with $w\ne\pm1$. Count a pair exactly when $B(T)\ne0$ and $Y(T)$ is a nonzero square different from one.

Indeed each such $T$ has $T^2-4$ nonsquare, since $w^p=w^{-1}\ne w$. Either square root $x$ satisfies

$$
1+hx^2=\frac{(2c+1)^2}{B(T)},\qquad
 x^2-4=\frac{x^2(2c+1)^2(T^2-4)}{(T+2)^2}.
$$

The latter is nonsquare. The ratio of the shifted roots has trace $T$, so it is one of the original inverse pair. This proves sufficiency. Necessity follows from the trace formula and $x\ne0,\pm1$. Distinct pairs give distinct squares by

$$
Y(T)-Y(S)=\frac{(2c+1)^2(T-S)}{B(T)B(S)}.
$$

Thus the pair count equals $s_p$.

**Exceptional case.** If $p\mid2c+1$ the shifted roots have sum zero. Now $w=-1$. If $e_p$ is odd then $s_p=0$. Otherwise all $x$ with nonsquare discriminant except $0,\pm1$ qualify and

$$
s_p=\frac12\left(\frac{p-1}2-
 \mathbf1_{\{(-1/p)=-1\}}-2\mathbf1_{\{(-3/p)=-1\}}\right).
$$

Here $(\cdot/p)$ denotes the Legendre symbol. There are $(p-1)/2$ traces with nonsquare discriminant from the inverse pairs in $U_p$ outside $\pm1$. We remove the forbidden values and identify opposite traces.

**Global count.** The answer is zero for even $k$. For odd $k$ it is

$$
\prod_{p\mid N} 2^t(s_p)_t,\qquad
 (s)_t=s(s-1)\cdots(s-t+1),
$$

with value zero when $t>s$ in any factor. The Chinese remainder theorem permits independent ordered choices of different squares at every prime and independent signs for their roots. Local distinctness is precisely the invertibility of every difference of squares.

## 3. Arbitrary fixed lengths

Choose $t+1$ distinct primes $\ell\equiv3\bmod4$ above five. Put

$$
D_\ell=(c+1)^\ell-c^\ell .
$$

Take $M$ a multiple of $120$, $2c+1$, all $2\ell$ and all $4D_\ell$. By the included common modulus lemma, for every fixed $\varepsilon>0$ and every sufficiently large $X$ there are at least $X^{1/168-\varepsilon}$ Carmichael numbers through $X$ with $N$ and all prime factors congruent to $-1\bmod M$. They have odd length and $M/2\mid e_p$, so $\ell\mid u_p$.

For each $\ell$ the elements of order $\ell$ give an odd number $(\ell-1)/2$ of traces. Each $T+2$ is a nonzero square since $(T+2)^{(p-1)/2}=w^{-(p+1)/2}=1$. We have

$$
\prod_T B(T)
 =\prod_{\operatorname{ord}(w)=\ell}((c+1)-cw)=D_\ell,
$$

by pairing inverses and using the factorization of a difference of powers, in which the factor for $w=1$ is one. Every odd prime $q\mid D_\ell$ is a square modulo $p$ by reciprocity since $p\equiv-1\bmod4q$. The integer $D_\ell$ is odd and coprime to $p$. Thus the product is a nonzero square. At least one factor is a square because the number of factors is odd. This gives a nonzero square $Y(T)$ for each $\ell$. Distinct orders give distinct traces and distinct squares. At most one of them is one, so $s_p\ge t$. The extra prime in the list absorbs this exclusion without any resultant estimate.

A finite list of pairs $(c,t)$ can be treated at once by taking a common multiple of the corresponding moduli. Separation is imposed within each list. For $N=460848109741111=967\cdot62791\cdot7589863$ and $c=1$ all $u_p=8$. The candidates $0,\pm\sqrt2$ for $T$ give $s_p=2$ at all three primes. There are $64$ single parameters and $512$ ordered separated pairs.
