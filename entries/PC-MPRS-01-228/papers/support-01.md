# Runs from distribution estimates for primes

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-228](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-228) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

The [main paper](manuscript.pdf) also proves sharper ranges by applying the primitive Dirichlet zero theorem. This note gives two ways to use the [main argument](manuscript.pdf) with an ordinary prime weight. Neither uses a signed sieve minorant or the shifted-prime comparison in the necessity argument of [PC-MPRS-01-221](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-221).

## Statement

Under conditions (1) and (2) of the paper, fix $m\ge2$ and $17/30<\theta<1$. For some fixed positive integers $H,k$ and constant $c_1>0$, for all sufficiently large $X$, $X\le y\le2X$ and $X^\theta\le Y\le X$,

$$
R_{m,H}(y,Y)\ge c_1YV(X)^{kr}(\log X)^{-k}.
$$

The [distribution lemma](support-04.pdf) gives this range. The [argument from Timofeev's theorem](support-03.md) suffices for $7/12<\theta<1$. For the existence of infinitely many runs the [long-interval proof](support-05.pdf) uses the classical Bombieri–Vinogradov theorem.

## Proof

Choose $\theta_0$ strictly between the applicable threshold and $\theta$. For each basic interval take $h=\lfloor X^{\theta_0}\rfloor$, $J=h-H$ and a fixed shift $0\le a\le H$. For the first route take a lower exponent $\tau$ strictly between $17/30$ and $\theta_0$ in the first line of the distribution lemma. A finite cover by dyadic scales suffices for $v+a$. For the second route use $x=2(v+a)$, $Z=h$ in the notation for the outer scale and maximum length. Choose $\epsilon>0$ such that $7/12+\epsilon<\theta_0$, then choose $c>0$ small enough for

$$
 Z\ge x^{7/12+\epsilon},\qquad Q=X^c\le Zx^{-11/20-\epsilon},\qquad c<\theta_0-1/2.
$$

In the second route the sum of the errors from removing proper prime powers is $O(Q\sqrt X\log^2 X)$. Both routes give the progression main term $J/\varphi(q)$ for the weight $\mathbf1_{\mathbb P}(n+a)\log(n+a)$, with a sum of maximum errors over $q\le Q$ of order $O_A(J(\log X)^{-A})$ for every fixed $A$.

Divide the weight by $\log(6X)$. On the intervals used it lies between zero and the prime indicator, and $d_{v,a}=1/\log(6X)$ satisfies $d_{v,a}\log X>1/2$ eventually. All choices of $c$ are independent of $H$ once $H$ is fixed as $X$ grows. Choose $0<t<c/2$, then $k,f$ and the tuple, which fixes $H$, then a sufficiently small $\eta$ in Section 3. Both distribution estimates permit the bounded change of length from $h$ to $J$.

The sieve gives $\gg hV(X)^{kr}/(\log X)^k$ candidates per block. In the two ranges separated at $\sqrt X$, the intervals for the cofactor or the prime factor have length $\gg X^{\theta_0-1/2}$. Thus the estimates in Section 4 apply with a fixed positive sieve exponent. They remove a vanishing proportion of the candidates by (2). A given starting prime represents at most $k$ tuples. Disjoint blocks cover a proportion $1-o(1)$ of the target since $h=o(Y)$.
