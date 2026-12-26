# Limit points of the totient ratio with restricted prime factors

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-048](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-048) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

For Carmichael numbers in one given progression with all prime divisors in a second reduced progression, we determine the entire interval of limiting totient ratios. We also count the numbers in any fixed open interval meeting that range, both at each permitted large length and without fixing the length.

## 1. Statement

Fix $d,M\ge1$ and $a,c\in\mathbb Z$ with $(a,d)=1$. Consider Carmichael numbers $N$ such that

$$
N\equiv c\bmod M,\qquad p\mid N\ \Longrightarrow\ p\equiv a\bmod d
$$

for prime $p$. Let $B=(c,M)$ and $C=\varphi(B)/B$. The included criterion from [PC-MPRS-01-020](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-020) decides nonemptiness and gives a finite list of permitted length classes. These classes specify which sufficiently large integers occur as $R=\omega(N)$.

**Theorem.** If the family is nonempty, the limit points of $\varphi(N)/N$ as $N\to\infty$ are exactly $[0,C]$, even along any one permitted length class. More precisely let $I$ be an open interval meeting $[0,C]$. Restrict to $\varphi(N)/N\in I$. For fixed $t>1$ let $C_R(I)$ be the resulting count at length $R$ through $R^{tR}$, and let $C(I,X)$ be the count at all lengths through $X$. Then

$$
\log C_R(I)=(t-1)R\log R+O(R\log\log R) \tag{1}
$$

at every sufficiently large permitted length, and, with iterated natural logarithms,

$$
1-\frac{\log C(I,X)}{\log X}
 =o\left(\frac{\log_4 X}{\log_3 X}\right). \tag{2}
$$

Constants and thresholds may depend on the fixed data, including $I$ and $t$. The latter estimate holds also in any one permitted length class. Neither estimate gives positive relative density.

For example, require $3\mid N$ and $p\equiv3\bmod8$ for every prime factor. Both parities of $R$ occur and the interval is $[0,2/3]$ for each parity. For unrestricted Carmichael numbers the density of the ratios in $[0,1]$ is recorded by [D. Larsen, p. 54](https://arxiv.org/pdf/2504.09056v2#page=54), who credits C. Pomerance. Our proof uses the counting theorem for two progressions. The estimates on the prime factors in its construction are needed in addition to the count.

## 2. A supply of extra divisors

Since $B\mid N$, every ratio lies in $[0,C]$. Fix one permitted length class with constant $a^R\bmod d$ and constant parity. Put $m=\operatorname{lcm}(d,M)$ and combine $c\bmod M$ and $a^R\bmod d$ to give $b\bmod m$. Then $(b,m)=B$ since $(a,d)=1$. Choose a unit class $u\bmod m$ with

$$
u\equiv a\bmod d,\qquad (u-1,m)\mid b-1 .
$$

Such a class exists by the two-factor completion argument in the criterion. In particular $u\not\equiv1\bmod q$ for each prime $q\mid B$.

Fix $H>\max(3,m)$. Examine primes $p>H$ congruent to $u\bmod m$ in increasing order. Retain $p$ unless a previously retained prime divides $p-1$. Denote the retained set by $\mathcal S$. We claim

$$
\sum_{p\in\mathcal S}1/p=\infty. \tag{3}
$$

Suppose the sum converges. For a finite initial segment $F$ of $\mathcal S$, discard from the original progression all classes $1\bmod q$ for $q\in F$. By the prime number theorem for a fixed modulus and partial summation, the reciprocal sum of the primes left through $X$ is $(c_F+o(1))\log\log X$, where

$$
c_F=\frac{1}{\varphi(m)}\prod_{q\in F}\left(1-\frac1{q-1}\right).
$$

The assumed convergence gives $\inf_F c_F>0$. Every remaining prime is retained or excluded by some $q\in\mathcal S\setminus F$. For odd prime $q$, no prime at most $2q$ is one modulo $q$. For $X>2q$ Brun–Titchmarsh and partial summation give

$$
\sum_{\substack{p\le X\\p\equiv1\bmod q}}\frac1p
 \ll\frac1{\varphi(q)}
 \left(\frac1{\log(X/q)}+\int_{2q}^{X}\frac{dt}{t\log(t/q)}\right)
 \ll\frac{1+\log\log X}q.
$$

Divide by $\log\log X$ and let $X\to\infty$ with $F$ fixed. We get $c_F\ll\sum_{q\in\mathcal S\setminus F}1/q$ with an absolute constant. This contradicts the positive lower bound as $F$ increases, proving (3).

## 3. Preserving the length class

Let $P$ be any fixed finite initial product of $\mathcal S$, allowing $P=1$. Impose also $P\mid N$. The new combined class $b'$ is $b\bmod m$ and zero modulo $P$. The new forced divisor is $BP$. We verify both parts of the criterion.

The primes of $P$ exceed $m$, hence are coprime to $\lambda(B)$. By construction $(P,\lambda(P))=1$ and $(m,\lambda(P))\mid b-1$. Together with the old forced-prime conditions these yield

$$
(mP,\lambda(BP))\mid b'-1.
$$

All forced primes have the required progression. For the free primes, choose $R$ in the specified class with $R-\omega(BP)\ge2$. In the original problem prescribe the first $\omega(P)$ free classes to be $u$. The two-factor completion argument supplies a list of remaining classes such that $B$ times the full free product is $b\bmod m$. Replace the prescribed positions by the actual primes of $P$. Lift each remaining class to a unit modulo $mP$ equal to $-1\bmod P$. The extra primes in the modulus are odd, so no new divisibility by a prime of $P$ occurs in a lifted class minus one. The product including $BP$ is now $b'\bmod mP$. This list witnesses every local product condition. Thus all sufficiently large lengths of the chosen class remain permitted with the additional divisibility.

## 4. Reaching an interval

Choose $z\in I\cap(0,C)$ and take $H$ so large that $[z-C/H,z]\subset I$. By (3), as we multiply successive primes into $P$, the quantity $C\varphi(P)/P$ decreases to zero, with each drop at most $C/H$. Stop at the first value at most $z$. The resulting fixed divisor $BP$ has ratio strictly inside $I$.

In the exact-length lower construction for the enlarged progression all primes outside $BP$ exceed $R^t/4$. Hence

$$
0\le C\frac{\varphi(P)}P-\frac{\varphi(N)}N
 \le\sum_{p\mid N,\ p\nmid BP}1/p\le4R^{1-t}.
$$

For (2) the construction uses primes above $Y/2$ outside $BP$, with $Y=y^{A\log_2 y/\log_3 y}$, $y=R/(\log R)^5$, and fixed $A>0$. The error is at most $2R/Y=o(1)$. Thus both constructions eventually stay in $I$. Their lower bounds and the unrestricted upper bounds give (1) and (2). There are finitely many length classes, so choosing a separate fixed prefix in each class is harmless. Applying (1) to shrinking neighborhoods in succession and taking strictly increasing lengths proves the limit-point assertion, including both endpoints.
