# A lower bound for Carmichael numbers in arithmetic progressions

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-044](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-044) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

We present a fixed-cutoff derivation of Pomerance's lower bound and keep track of the number of factors modulo an arbitrary fixed integer. The cutoff issue and a resolution by divisor layers are already documented in the public formalization of the preprint. The argument here groups divisors by size.

## Statement and prior work

Let $M\ge2$, $(a,M)=1$, $h\ge1$ and $u\in\mathbb Z$ be fixed. Write $C(X)$ for the number of Carmichael numbers $N\le X$ for which every prime divisor is $a\bmod M$ and $\omega(N)\equiv u\bmod h$. With $\log_j$ denoting iterated natural logarithms, we prove

$$
\liminf_{X\to\infty}\frac{\log C(X)}{\log X}\log_3 X
 \ \ge\ \frac5{12}\log(3/2)>\frac16 . \tag{1}
$$

Taking $h=\operatorname{ord}_M(a)$, $u=1$ ensures $N\equiv a\bmod M$ and gives the lower bound $X^{1/(6\log_3 X)}$ of [C. Pomerance, Theorem 1](https://math.colgate.edu/~integers/graham19/graham19.pdf#page=2). See also [T. Wright](https://arxiv.org/abs/1212.5850) for infinitude in reduced progressions, and [D. Larsen, Theorem 1](https://arxiv.org/pdf/2504.09056v2#page=6) for a stronger lower bound on the product in every compatible progression. This note follows Pomerance's construction and makes no claim of optimality or priority. A different approach with additional prime estimates appears in [PC-MPRS-01-019](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-019).

## The two bounds on the modulus

In [Alford, Granville and Pomerance, p. 705, (0.3)](https://math.dartmouth.edu/~carlp/PDF/paper95.pdf#page=3), fix $0<B<5/12$. For large $x$ there are at most $O_B(1)$ exceptional integers, all exceeding $\log x$. For a modulus $n$ divisible by none of them and a reduced class, the estimate $\pi(z;n,b)\ge\pi(z)/(2\varphi(n))$ requires

$$
n\le\min(x^B,z/x^{1-B}).
$$

Compare [Pomerance, p. 3](https://math.colgate.edu/~integers/graham19/graham19.pdf#page=3) with [the joint congruence on p. 4](https://math.colgate.edu/~integers/graham19/graham19.pdf#page=4). With the combined modulus $n=ML$ and the stated cutoff $z=dx^{1-B}$, $d\mid L$, the second requirement becomes $ML\le d$, impossible for $M\ge2$. This concerns that particular application of the estimate.

The [Google DeepMind formalization notes, item 1](https://github.com/google-deepmind/formal-papers-2021/blob/44d59df0aa601f2129f6a1eab8d44caedfddbccc/arxiv/2101.09906/README.md), for [arXiv:2101.09906v1](https://arxiv.org/pdf/2101.09906v1), document the issue and a repair. They choose a layer $\omega(d)=m$ maximizing $\binom{\omega(L)}m2^m$ and use a larger cutoff proportional to $d$. The project records the exceptional-modulus estimate as a published external input. Its description concerns the preprint. We have not replayed that Lean development. Here we take $z=x$ for every $d$ and group by numerical size.

## The initial primes

Set $\mu=h\varphi(4M)$, divisible by four. For $y\to\infty$ put $Y=y(\log y)^2$. Take $\mathcal Q_0$ to consist of the primes $q\in(y,Y]$ with $q\equiv-1\bmod\mu$ and $q-1$ having all prime factors at most $y$. For $L_0=\prod_{q\in\mathcal Q_0}q$,

$$
|\mathcal Q_0|\sim y\log y/\varphi(\mu),\quad
 \log L_0\sim Y/\varphi(\mu),\quad
 \sum_{q\in\mathcal Q_0}1/q=o(1).
$$

These are the estimates of [Pomerance, (1)–(2)](https://math.colgate.edu/~integers/graham19/graham19.pdf#page=3), with a different fixed auxiliary modulus. Indeed the prime number theorem in the progression gives the count before the smoothness restriction. Excluded primes have the form $jr+1$ for $r>y$ prime and $j\le(\log y)^2$. The two-linear-form upper sieve for $r,jr+1$ gives $O(Y/(\varphi(j)(\log y)^2))$ for even $j$. Odd $j$ contribute nothing. The sum over $j$ is $O(y\log\log y)$ by $\sum_{j\le t}1/\varphi(j)\ll\log(2t)$, which follows by expanding $j/\varphi(j)=\sum_{d\mid j}\mu_{\rm M}(d)^2/\varphi(d)$ with the Möbius function $\mu_{\rm M}$. The reciprocal sum over the entire interval is $o(1)$ by Mertens' theorem.

Take $x=(ML_0)^{1/B}$. For each exception dividing $ML_0$ delete from $\mathcal Q_0$ one of its prime factors above $y$, possible since $M<\log x$ is fixed. Let $L$ be the product of the remaining $s$ primes. All three estimates persist. Now $ML\le x^B$ avoids every exceptional divisor.

## A single interval of divisors

Since $\sum_{d\mid L}2^{\omega(d)}=3^s$, among the $O(\log x)$ dyadic intervals there is one $[D,2D)$ with

$$
\sum_{\substack{d\mid L\\D\le d<2D}}2^{\omega(d)}\gg3^s/\log x.
$$

For each such $d$ require $p\le x$, $p\equiv a\bmod M$, $p\equiv1\bmod d$, and $p$ a square unit at every prime of $L/d$. These conditions give $\varphi(L/d)/2^{s-\omega(d)}$ reduced classes modulo $ML$. Both modulus bounds now hold. Summing the progression estimate gives at least a constant times

$$
\frac{x\,2^{\omega(d)}}{\varphi(M)\varphi(d)2^s\log x} . \tag{2}
$$

Discard $p$ if $q\mid(p-1)/d$ for some $q\mid L$. For $q\mid d$ the extra divisibility selects one lift of each class modulo $qML$ and multiplies the totient by $q$. For $q\nmid d$ it restricts the original $(q-1)/2$ square units to one, within modulus $ML$. Brun–Titchmarsh applies in either case since $\log(x/(qML))\gg_B\log x$. The loss for each $q$ is $O_B(1/q)$ times (2), so the total is negligible.

For each remaining pair $k=(p-1)/d\le x/D$ and $(k,L)=1$. Sum (2) using $\varphi(d)<2D$ and average. Some fixed $k$ gives

$$
r_0\gg_{M,B}(3/2)^s/(\log x)^2
$$

different primes $p=1+dk$. All are square units modulo $L$. Indeed for a fixed $k$ each prime determines $d$. The single extra power of $\log x$ lost by grouping will not affect (1).

## Controlling length and product

Let $G$ be the group of squares among units modulo $L$. Its exponent $\lambda$ is the least common multiple of the $(q-1)/2$ for $q\mid L$. These integers are odd and coprime to $h$ because $q\equiv-1\bmod\mu$. Since every full prime power of $\lambda$ is at most $Y$ and supported on primes at most $y$,

$$
\lambda\le Y^{\pi(y)}=\exp((1+o(1))y),\qquad \log|G|=O(Y).
$$

Put $J=1+\log|G|/\log2$. Begin with the $r_0$ primes as indexed elements of $G$. If some nonprincipal character of the current group is nonidentity on fewer than $r_0/(2J)$ remaining elements, discard these and pass to the kernel. At most $J-1$ steps are possible, leaving a subgroup $H$ and $r\ge r_0/2$ elements.

Choose each of them independently with probability $\rho=t/r$, $t=e^{5y}$. We have $\rho=o(1)$ since $\log r\ge(\log(3/2)+o(1))s$ and $s/y\to\infty$. In $H\times\mathbb Z/h\mathbb Z$ the transform of the product and length is

$$
\prod_p(1-\rho+\rho\,\xi\chi(p)),\qquad \xi^h=1 .
$$

If $\xi\ne1$ every phase differs from one since $(h,\lambda)=1$. Otherwise a nonprincipal $\chi$ has at least $r_0/(2J)$ such phases. For each, $1-\Re(\xi\chi(p))\gg_h \lambda^{-2}$. Squaring the absolute value of each factor gives $1-2\rho(1-\rho)(1-\Re(\xi\chi(p)))$. Every nonprincipal transform is therefore bounded by

$$
\exp(-c_h t/(J\lambda^2))=o(1/(h|H|)).
$$

By orthogonality the probability of product one modulo $L$ and length $u\bmod h$ is $(1+o(1))/(h|H|)$. The probability that the length is outside $t(1\pm1/y)$ is at most $2e^{-t/(3y^2)}=o(1/(h|H|))$ by Chernoff. Each qualifying subset has probability at most $\rho^{t(1-1/y)}$. Thus the number $A$ of such subsets in that window satisfies

$$
\log A\ge t(1-1/y)(\log r-\log t)-\log(2h|H|)
 \ge(1-o(1))ts\log(3/2).
$$

Each product is one modulo both $k$ and $L$. As $(k,L)=1$, each predecessor $dk$ divides the product minus one. Korselt's criterion applies because the factors are distinct and their number tends to infinity. Different subsets give different products.

## Using every large cutoff

For fixed $\eta>0$ define $y$ by

$$
\log X=\frac{1+\eta}{B\varphi(\mu)}e^{5y}y(\log y)^2 .
$$

This right side is continuous, strictly increasing for $y>1$ and unbounded. No continuity of $L_0$ is needed. For large $X$ every product satisfies $\log N\le t(1+1/y)\log x\le\log X$. Also $\log_3 X=\log y+O(1)$. Consequently the liminf in (1) is at least $B\log(3/2)/(1+\eta)$. Let $B\uparrow5/12$ and $\eta\downarrow0$ after taking the liminf. Finally $\log(3/2)>2/5$ by the power series for $\log((1+v)/(1-v))$ at $v=1/5$. This proves (1).
