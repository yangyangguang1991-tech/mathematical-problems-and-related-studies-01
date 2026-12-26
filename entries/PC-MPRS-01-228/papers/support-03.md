# Timofeev's theorem for primes in short arithmetic progressions

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-228](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-228) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

N. M. Timofeev, [*Distribution in the mean of arithmetic functions in short intervals in progressions*](https://doi.org/10.1070/IM1988v030n02ABEH001013), Math. USSR-Izv. 30 (1988), translated from the [Russian article](https://www.mathnet.ru/eng/im1297) in volume 51 (1987). See Theorem 1 and its corollary, Russian pp. 343–344 and English pp. 317–318. We use the theorem and corollary as external results. Compare [Kumchev, (1.4) and (1.6)](https://tigerweb.towson.edu/akumchev/a12.pdf#page=2).

## The centering term

Write $L=\log x$, $y\le x$. The maxima below are over $(a,q)=1$, $x/2\le N\le x$ and $0<h\le y$. Set

$$
D_g=\sum_{q\le Q}\max_{a,N,h}
 \left|\sum_{\substack{N<m\le N+h\\m\equiv a\pmod q}}g(m)
 -\frac1{\varphi(q)}\sum_{\substack{N<m\le N+h\\(m,q)=1}}g(m)\right|.
$$

Let $D$ use $g=\Lambda$ in the first sum and $h/\varphi(q)$ as the centering term. For $q=1$ the summand of $D_\Lambda$ vanishes identically. The summand of $D$ for $q=1$ measures the ordinary prime number theorem error.

Theorem 1 includes $\Lambda$ and gives, for fixed $A,\epsilon,\delta>0$ and $x^{7/12+\epsilon}\le y\le x$,

$$
D_\Lambda\ll_{A,\epsilon,\delta} Qx^{11/20+\delta}+y L^{-A}.
$$

For $x^{3/5}L^{2(A+64)+1}\le y\le x$ the other estimate is $D_\Lambda\ll_A L^{64}Q\sqrt x+yL^{-A}$. The corollary gives $D\ll yL^{-A}$ in the longer range with $Q=yx^{-1/2}L^{-A-64}$, and for fixed $y=x^\vartheta$, $7/12<\vartheta\le1$, with $Q=yx^{-11/20-\delta}$. In the latter case the implied constant can depend on $\vartheta$. The proof of the corollary also uses an ordinary short-interval estimate.

## Uniformity for varying lengths

Fix $0<\epsilon\le5/12$ and put $\alpha=7/12+\epsilon/2$. In the fixed-exponent corollary choose $0<\delta_0<\alpha-11/20$ so that the modulus range contains 1. It follows that

$$
\sup_{X/2\le M\le X,\ 0<s\le X^\alpha}
 \left|\sum_{M<m\le M+s}\Lambda(m)-s\right|
 \ll_{\epsilon,A} X^\alpha(\log X)^{-A-2}.
$$

Split $(N,N+h]$ into at most $1+y/x^\alpha$ intervals of length at most $x^\alpha$. Apply this bound with $X=x$ if the new left endpoint is at most $x$, and $X=2x$ otherwise. Every new start is at most $2x$. The total error is $O_{\epsilon,A}(yL^{-A-2})$ uniformly in $x^{7/12+\epsilon}\le y\le x$.

Removing the terms with $(m,q)>1$ costs $O(\omega(q)\log x)=O(L^2)$ before division by $\varphi(q)$, since only powers of primes dividing $q$ occur. The identity $q/\varphi(q)=\sum_{d\mid q}\mu^2(d)/\varphi(d)$ and convergence of $\sum_d\mu^2(d)/(d\varphi(d))$ give $\sum_{q\le Q}1/\varphi(q)\ll\log(2Q)$. Consequently, for $1\le Q\le x$,

$$
D\le D_\Lambda+O_{\epsilon,A}(yL^{-A-1}+L^3).
$$

For $Q\le yx^{-11/20-\delta}$ apply Theorem 1 with $\delta/2$. The first error is at most $yx^{-\delta/2}$. Hence $D\ll_{\epsilon,\delta,A} yL^{-A}$, uniformly in this range. Keeping only primes with weights $\log p$ costs at most $O(Q\sqrt x L^2)$, which is absorbed as well.

For fixed $7/12<\theta<1$ and $B\ge0$, let $y=x^\theta/(\log x)^B$, $\epsilon=(\theta-7/12)/2$ and $\delta=(\theta-11/20)/2$. The range contains all $Q\le x^{(\theta-11/20)/2}/(\log x)^B$ eventually. This argument is for fixed $\epsilon$ and gives no endpoint assertion at $7/12$. The [other distribution lemma](support-04.pdf) uses different zero-density estimates.
