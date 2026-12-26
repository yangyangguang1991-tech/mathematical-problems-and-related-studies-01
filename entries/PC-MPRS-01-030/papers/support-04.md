# Sieve estimates for the two auxiliary primes

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-030](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-030) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

The first estimate provides a family of primes with a small common multiple of their half-predecessors. The second gives primes in a prescribed class, with a rough squarefree half-predecessor. No bound on the reciprocal sum of the prime divisors of the varying modulus is needed in the second estimate.

## 1. A common multiplier

Fix $24\mid Q$, $\gcd(b,Q)=1$, $\gcd(b-1,Q)=2$ and $0<B<5/12$. For all sufficiently large $y$ we construct $J\ge\exp(cy/\log y)$ distinct primes $p\le\exp(C_1y)$ congruent to $b\bmod Q$, with

$$
 N=\operatorname{lcm}_p\big((p-1)/2\big),\qquad
 \gcd(N,Q)=1,\qquad \log N=O_{B,Q}(y),\qquad
 \sum_{\ell\mid N,\ \ell\ {\rm prime}}\frac1\ell=O_{B,Q}(1).
$$

One can omit any fixed finite set of primes. Let

$$
 A_0=Q\prod_{q\le\sqrt y,\ q\nmid Q}q,\qquad
 L_0=\prod_{y/2<q\le y}q,\qquad x=(A_0L_0)^{1/B},
$$

where $q$ ranges over primes. For large $y$, $\gcd(A_0,L_0)=1$. Extend the prescribed class by $-1$ at each prime of $A_0/Q$. By the prime number theorem $\log A_0=O_Q(\sqrt y)$, $\log L_0\sim y/2$, $\omega(L_0)\sim y/(2\log y)$.

Use [Alford, Granville and Pomerance, p. 705, (0.3) and Section 2](https://math.dartmouth.edu/~carlp/PDF/paper95.pdf#page=3) with both the outer parameter and the prime limit equal to $x$. The bound on the modulus is $\min(x^B,x/x^{1-B})=x^B$. Omit multiples of the $O_B(1)$ exceptional integers, each exceeding $\log x$. For every such integer dividing $A_0L_0$, delete one of its prime divisors from $(A_0/Q)L_0$. Such a prime exists since $\log x>Q$ eventually. Denote the remaining products by $A,L$, retaining $Q\mid A$ and the original $x$. At deleted primes no congruence is imposed.

For every $d\mid L$ prescribe the extended class modulo $A$ and 1 modulo $d$. This gives $\gg x/(\varphi(A)\varphi(d)\log x)$ primes $p\le x$. Some dyadic interval $[D,2D)$ contains $\gg 2^{\omega(L)}/\log x$ such divisors $d$. Count pairs $(p,d)$ there and group by $k=(p-1)/d\le x/D$. Some fixed $k$ occurs at least

$$
 \gg \frac{2^{\omega(L)}}{A(\log x)^2}
 \ge\exp\big((\tfrac12\log2+o(1))y/\log y\big)
$$

times, with distinct primes since $p=1+kd$. As $p\equiv3\bmod4$ and $d$ is odd, $k/2$ is odd. Thus $N=(k/2)\operatorname{lcm}_p d\le xL$, and $\gcd((p-1)/2,Q)=1$ for each $p$. The prime factors of $N$ up to $\sqrt y$ can come only from the bounded set of deletions. Those between $\sqrt y$ and $y$ have reciprocal sum at most $\log2+o(1)$, and larger ones contribute at most $\log N/(y\log y)$. This proves the first estimate.

## 2. A rough squarefree half-predecessor

Fix $C>0$. Suppose $8\mid B_0$, $B_0\le(\log X)^C$, $\gcd(a,B_0)=1$ and $\gcd(a-1,B_0)=2$. Set

$$
 M=B_0/2,\quad w=(a-1)/2\bmod M,\quad
 S(B_0)=\prod_{q\mid B_0,\ q>2}\frac q{q-2},\quad
 \mathcal V=\frac{X S(B_0)}{B_0\log^2 X}.
$$

There exist absolute constants $\delta>0$ and integer $T\ge1$ such that $\gg\mathcal V$ primes $X<p\le2X$, $p\equiv a\bmod B_0$, have $d=(p-1)/2$ squarefree and every prime divisor $\ell$ of $d$ satisfies $\ell\ge X^\delta$ and $v_2(\ell-1)<T$. The lower threshold for $X$ may depend on $C$. We have $d\equiv w\bmod M$, with $w$ a unit and $d$ odd.

### 2.1. Common upper and lower weights

Sieve a set of objects at selected odd primes below $Z$. For squarefree $r$ supported on these primes let the number of objects failing the test at every prime of $r$ be $\mathcal X g(r)+R_r$, where $g$ is multiplicative, $g(1)=1$, $0\le g(q)\le2/q$. For absolute $K_0$ the count surviving all tests lies between

$$
 \tfrac12\mathcal X V-\sum_{r\le Z^{K_0}}|R_r|
 \quad\text{and}\quad
 2\mathcal X V+\sum_{r\le Z^{K_0}}|R_r|,\qquad
 V=\prod_{q<Z}(1-g(q)).
$$

The product and error sums use only the indicated primes and squarefree products. Group primes in $[Z^{2^{-i-1}},Z^{2^{-i}})$, $i\ge0$. Each nonempty block has $\sum g(q)\le C_0$ by Mertens. Let $I_i$ indicate survival there, $U_i$ the inclusion-exclusion sum through degree $2k_i$ and $E_i$ the unsigned term of degree $2k_i+1$, with $k_i=K+i$. By Bonferroni and telescoping,

$$
 0\le I_i\le U_i,\quad U_i-I_i\le E_i,\qquad
 \prod_i U_i-\sum_i E_i\prod_{j\ne i}U_j
 \le\prod_i I_i\le\prod_i U_i.
$$

The number of selected primes in each block determines which summand can contribute, so every coefficient has absolute value at most one. Also $\log r/\log Z\le\sum_{i\ge0}(2K+2i+1)2^{-i}=4K+6=K_0$.

For the main terms take independent failures with probabilities $g(q)$. The block product $v_i=\mathbb E I_i$ is at least $e^{-3C_0}$ since $-\log(1-u)\le3u$ up to $2/3$. Also $e_i=\mathbb E E_i\le C_0^{2k_i+1}/(2k_i+1)!$ and $v_i\le\mathbb E U_i\le v_i+e_i$. Choose $K$ with $\sum e_i/v_i<1/2$. Then $\prod\mathbb E U_i\le e^{1/2} V$, and the lower expression has expectation at least $(1-\sum e_i/v_i)\prod\mathbb E U_i$. This proves both estimates. Set $\eta=1/(3K_0)$.

### 2.2. The lower bound and large squares

Take $0<\delta\le\eta$, $z=X^\delta$. Sieve the primes $p$ in the required class by the condition that $d$ have no prime divisor below $z$. Since $\gcd(d,B_0)=1$, only odd $q\nmid B_0$ are relevant. For squarefree products $r$ of them the extra condition $p\equiv1\bmod r$ gives one reduced class modulo $B_0r$. Hence take

$$
 \mathcal X=\frac{\operatorname{Li}(2X)-\operatorname{Li}(X)}{\varphi(B_0)},
 \qquad g(q)=\frac1{q-1}.
$$

For $t=X,2X$ and every fixed $U>0$, the [Bombieri–Vinogradov theorem](https://ford126.web.illinois.edu/sieve2023.pdf#page=35) gives

$$
 \sum_{m\le X^{2/5}}\max_{\gcd(v,m)=1}
 \left|\pi(t;m,v)-\operatorname{Li}(t)/\varphi(m)\right|
 \ll_U X/(\log X)^U.
$$

The moduli $B_0r\le(\log X)^C X^{1/3}\le X^{2/5}$ are distinct. Taking $U>C+3$ makes the total error $o(\mathcal V)$. For $z>B_0$, the identity $1-1/(q-1)=(1-1/q)(1-1/(q-1)^2)$ and Mertens give

$$
 \frac1{\varphi(B_0)}
 \prod_{\substack{2<q<z\\q\nmid B_0}}\left(1-\frac1{q-1}\right)
 \asymp\frac{S(B_0)}{B_0\log z}.
$$

This leaves at least $c_0\mathcal V/\delta$ primes for some absolute $c_0>0$. If a square $q^2$ still divides $d$, then $q\ge z$ and $d\le X$. Even counting all integer $d$ this costs $\ll\sum_{q\ge z}X/q^2\ll X/z=o(\mathcal V)$.

### 2.3. A sieve for two primes

Write $d=j\ell$ with $\ell$ prime, $1\le j\le X/z$, all prime factors of $j$ at least $z$, and $Y=X/j\ge z$. For fixed $T$ take $L=M$ or $L=\operatorname{lcm}(M,2^T)$. Uniformly in the class $v\bmod L$ the number of primes $\ell$ satisfying

$$
 (X-1)/(2j)<\ell\le(2X-1)/(2j),\quad
 \ell\equiv v\pmod L,\quad 2j\ell+1\ \text{prime}
$$

is at most

$$
 C_1\,\frac{Y S(B_0)}{L\log^2Y}. \tag{1}
$$

Here $C_1$ is absolute. The threshold for $X$ can depend on $C,\delta,T$. Sieve the integers $u$ in the class by the divisors of $u(2ju+1)$ below $Z=Y^\eta$. Both required primes exceed $Z$ eventually. At each odd $q\nmid L$ there is one root if $q\mid j$ and two otherwise. Take $\mathcal X=Y/(2L)$ and $g(q)$ equal to this root count divided by $q$. The Chinese remainder theorem gives $R_r=O(2^{\omega(r)})$. Thus

$$
 \sum_{r\le Y^{1/3}}2^{\omega(r)}
 \le\sum_{r\le Y^{1/3}}\tau(r)\ll Y^{1/3}\log Y
 =o(Y/(L\log^2Y)).
$$

The correction for primes dividing $j$ is at most $\prod_{q\mid j}(1+1/(q-2))=1+o(1)$ since they are at least $X^\delta$ and there are at most $1/\delta$ of them. The odd prime divisors of $L$ are precisely those of $B_0$, and $Z>B_0$ eventually. The identity $1-2/q=(1-1/q)^2(1-1/(q-1)^2)$ gives the required product bound $\ll S(B_0)/\log^2 Z$. The absolute choice of $\eta$ proves (1).

For $j=1$, use $L=M$, $v=w$ to discard all prime values of $d$, at cost at most $2C_1\mathcal V$. Now fix $\delta$ small enough that $2C_1<c_0/(4\delta)$. The independence of $C_1$ from $\delta$ is essential here.

### 2.4. The common power of two

If some $\ell\mid d$ is 1 modulo $2^T$, we now have $j>1$ and hence $j\ge z$. Put $g=\gcd(M,2^T)$ and $L=M2^T/g$. The classes $\ell\equiv wj^{-1}\bmod M$ and $\ell\equiv1\bmod 2^T$ are compatible precisely when $j\equiv w\bmod g$, since $\gcd(j,M)=1$. When compatible they give one class modulo $L$. The factor gained per $j$ is $g/2^T$. For $j=1$ and $2^T\mid M$ the extra test might have been automatic, which explains the preceding removal.

We have the uniform bound

$$
 \sum_{\substack{1<j\le X/z,\ j\equiv w\bmod g\\
                 q\mid j\Rightarrow q\ge z}}\frac1j
 \ll\frac{\log(2/\delta)}{\delta g}. \tag{2}
$$

Write $j=rq$ for any prime factor $q$, allowing all representations for an upper bound. The remaining factors contribute at most $\prod_{z\le q\le X}(1-1/q)^{-1}\ll1/\delta$. For fixed $r$, the prime $q$ lies in the class $wr^{-1}\bmod g$ since $r$ is odd. Uniformly in reduced classes $v$, [Brun–Titchmarsh](https://doi.org/10.1112/S0025579300004708) gives $\pi(t;g,v)\ll t/(g\log t)$ for $t\ge z$ once $z\ge g^2$, since $g$ is a power of two. By partial summation the reciprocal prime sum in this class on $[z,X]$ is $\ll\log(2/\delta)/g$. The constant is independent of $T$. This proves (2).

Using $\log Y\ge\delta\log X$ and (2), summation of (1) over these $j$ costs

$$
 \ll \frac{g}{2^T\delta^2}\mathcal V
       \frac{\log(2/\delta)}{\delta g}
 =\frac{\log(2/\delta)}{2^T\delta^3}\mathcal V.
$$

With $\delta$ already fixed choose $T$ so that the bound including its constant is at most $c_0\mathcal V/(4\delta)$. Then take $X$ large enough to absorb the remaining errors. This leaves $\gg\mathcal V$ primes with all stated properties.

For the application see [the auxiliary product](support-03.md).
