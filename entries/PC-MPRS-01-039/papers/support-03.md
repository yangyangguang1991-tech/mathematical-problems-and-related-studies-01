# Three logarithmic counts in shrinking windows

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-039](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-039) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

For cyclic products we compute the logarithmic displacement of the minimum from a primorial by a weighted vertex cover in a forest. Centering at this cost gives a counting asymptotic in windows wider than the error in this approximation, including the scale of the original displacement bound. We give a separate sufficient center for Carmichael products and treat prescribed progressions.

## The centers

Fix $B>0$, let $R\to\infty$, $m\le(\log R)^B$, and $(a,m)=1$. Count only primes $p\equiv a\bmod m$, unless otherwise specified. Put $P$ equal to the $R$th such prime, $\Theta=\sum_{p\le P}\log p$, and

$$
y=R/(\log R)^3,\quad b=\frac{m}{\varphi(m)}\frac{\log\log R}{\log R},
 \qquad c_0=\pi\sqrt{2/3}.
$$

Use $M(X),A(X),H(X)$ for counts through $X$ of squarefree, cyclic and Carmichael numbers, respectively, with exactly $R$ prime factors in the class and no others. Cyclic means $(n,\varphi(n))=1$. Write $C_R,S_R$ for the cyclic and Carmichael minima.

On the progression primes $y<p\le P$ form the graph with an edge from $q$ to $p$ when $q\mid p-1$. Give $p$ cost $\log(P/p)$. Define

$$
D=\min\left\{\sum_{p\in V}\log(P/p): V\text{ meets every edge}\right\},
 \qquad
 E=\sum_{\substack{p\le P\\P^+(p-1)>y}}\log(P/p),
$$

where $P^+$ considers all primes, with $P^+(1)=1$. The graph is a forest. Each vertex has at most one incoming edge since $y^2>P$, so the largest vertex on an undirected cycle would be impossible. The majorant $E$ counts a predecessor with a large prime factor even if that factor is outside the progression.

**Theorem.** Uniformly in the stated range,

$$
0\le D\le E\ll_B Rb,\qquad
 \Theta+D\le\log C_R\le\Theta+D+O_B(Rb^2),\qquad
 \log S_R\le\Theta+E+O_B(Rb^2). \tag{1}
$$

Suppose $\beta\to0$ and $b^2=o(\beta)$. Then

$$
\log M(e^{\Theta+\beta R})\sim
 \log A(e^{\Theta+D+\beta R})\sim c_0 R\sqrt\beta. \tag{2}
$$

One can replace $\Theta+D$ in the cyclic formula by $\log C_R$. For squarefree products alone it suffices that $\beta\ge(\log R)^{-J}$ for any fixed $J>0$. For Carmichael products,

$$
\log H(e^{\Theta+E+\beta R})\ge(c_0-o(1))R\sqrt\beta,
 \quad
 \log(1+H(e^{\Theta+D+\beta R}))\le(c_0+o(1))R\sqrt\beta. \tag{3}
$$

Thus if $E-D=o(R\beta)$ the asymptotic holds for the Carmichael count centered at $\log S_R$. In particular, for $b=o(\beta)$ all three counts have this asymptotic at $\Theta+\beta R$ on the logarithmic scale. Any of these log cutoffs can be perturbed by $o(R\beta)$ by monotonicity.

For $m=1$, [Webster and Webster, Theorem 3.11](https://arxiv.org/pdf/2611.21013v1#page=9) concerns fixed positive excess. Their [Remark 3.14](https://arxiv.org/pdf/2611.21013v1#page=11) gives the small-excess expansion of the rate. A varying window requires uniform estimates. In particular the cyclic formula (2) includes $\beta\asymp b$. At that scale (3) may have different centers, so we do not infer the same conclusion for $H$ without control of the gap.

## The finite optimization

For a vertex $p$ let $I_p,O_p$ be the costs in its subtree with $p$ included in, or omitted from, the cover. With sums over its children,

$$
I_p=\log(P/p)+\sum_q\min(I_q,O_q),\qquad O_p=\sum_q I_q.
$$

Indeed omission forces every child into the cover, and inclusion leaves them independent. Sum $\min(I_p,O_p)$ at the roots to compute $D$. Products of the rational numbers $P/p$ in place of sums of logarithms give exact comparisons. A minimizing cover can omit all isolated vertices. The vertices with a large prime factor of their predecessor meet every edge, so $D\le E$.

Use the sieve (S) of [PC-MPRS-01-015](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-015), included locally. Call primes above $y$ with $P^+(p-1)\le y$ admissible. Through $2P$ there are $O_B(Rb)$ primes with $P^+(p-1)>y$, and their total cost through $P$ is $O_B(Rb)$ by integration. Thus the graph has $O_B(Rb)$ nonisolated vertices. For any product counted by $A$, its logarithm minus $\Theta$ is exactly the total cost of omitted primes through $P$ plus $\log(p/P)$ summed over added primes above $P$. The omitted vertices meet every edge. This proves the lower bound for $C_R$.

For the cyclic upper bound discard progression primes through $y$ and a minimizing cover without isolated vertices. The remaining set is cyclic. Add the smallest admissible primes above $P$ to restore length $R$. The small primes cost at most $\pi(y)\log P=O(y)=o(Rb^2)$. There are $O_B(Rb)$ replacements, each at cost $O_B(b)$, since Siegel–Walfisz gives $(K+o(1))Rb$ primes in $(P,P(1+Kb)]$ for any fixed $K>0$. Take $K$ larger than the constants for all the deletions and inadmissible primes. Every added prime is compatible with the retained primes, all larger than $y$.

For the Carmichael upper bound use instead the admissible primes through $P$, discarding at cost $E+O(y)$. As in [PC-MPRS-01-015](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-015), prepare completion for every admissible core prime through $2P$. Discard those dividing the enlarged modulus, an additional $O(\log R)$ primes at cost $O((\log R)^2)$. Use the first $R-r-h$ available primes, where $r+h=O_B(y)$ primes are used for completion. If necessary first restore length $R$ and drop the last $r+h$. The contribution of completion to the logarithm is $O_B(y\log R)=o(Rb^2)$. The target is compatible because each predecessor has the same gcd with $m$. The analytic inputs enter only for the Carmichael assertions, through this construction.

## Upper counts

Take $s=\pi/\sqrt{6\beta}$. For the squarefree count encode each product by its deletions and additions relative to the first $R$ progression primes. Relax equality of their numbers and apply an exponential weight. Then

$$
\log M(e^{\Theta+\beta R})
 \le s\beta R+\sum_p \log(1+e^{-s|\log(p/P)|}).
$$

The sum is over all primes of the progression. Outside $[P/2,2P]$ it is $O(R\,2^{-s})$ by the dyadic prime count above $2P$ and the total count below $P/2$. In the middle, Siegel–Walfisz and bounded variation replace the sum by the integral against $dx/(\varphi(m)\log x)$ with error $o(R/s)$ since $s$ is at most a fixed power of $\log R$. Set $v=s\log(x/P)$. As $P/(\varphi(m)\log P)\sim R$, dominated convergence gives

$$
\sum_p\log(1+e^{-s|\log(p/P)|})
 =\frac R s\left(\int_{\mathbb R}\log(1+e^{-|v|})\,dv+o(1)\right)
 =\frac R s(\pi^2/6+o(1)).
$$

The integral follows by integrating the alternating logarithm series. This proves the squarefree upper bound.

For cyclic products, fix the set of omitted nonisolated vertices. Its cost is at least $D$. The remaining choices have budget $\beta R$ at the second center in (2), so the same product majorant applies. There are at most $2^{O_B(Rb)}$ possible fixed sets and $b=o(\sqrt\beta)$. This proves the cyclic upper bound, and also the upper bound in (3) by inclusion.

## Balanced replacements

Use three increasing lists of primes through $2P$. For the squarefree count take every progression prime. For the cyclic count take the primes left through $P$ after removing the small primes and the cover, followed by admissible primes above $P$. For the Carmichael count take all admissible primes avoiding the enlarged modulus, after fixing the auxiliary construction. Write $q_i$ for the elements and $n=R$ in the first two cases, $n=R-r-h$ in the third. Every subset of the cyclic list is cyclic. Every $n$-element subset of the third list can be completed, and the original subset can be read off from the resulting integer since completing primes exceed $2P$.

Start with $q_1,\ldots,q_n$. By the proof of (1) the logarithm including any required completion is bounded by the appropriate center plus $o(\beta R)$, using the full logarithmic allowance for completing primes. Let $K=\lfloor R\beta^{1/4}\rfloor$. Uniformly for $|j|\le K$,

$$
\log(q_{n+j}/P)=j/R+O_B\left((j/R)^2+b\right). \tag{4}
$$

For the squarefree list one may use the error $O_{B,J}((j/R)^2+|j|/(R\log P)+(\log R)^{-J-2})$ in the wider range in (2). Indeed the list differs from the complete progression list by $O_B(Rb)$ primes, with no deletions for the squarefree list. The offset $|n-R|$ is within the same allowance. Take $J\ge2$ for the common range. On $[P/2,2P]$, Siegel–Walfisz with arbitrarily large logarithmic saving gives the increment of the count from $P$ to $P e^v$, divided by $R$, as

$$
v+O_B(v^2+|v|/\log P)+O_{B,J}((\log R)^{-J-3}).
$$

Inverting gives (4) in the first range. In the squarefree case for very small $\beta$ retain the additional error $O(|j|/(R\log P))$ in (4). It contributes only a relative $O(1/\log P)$ to the linear cost.

Fix $0<\epsilon<1$. Choose subsets $U,V\subseteq\{1,\ldots,K\}$ of equal cardinality, each with element sum at most $D'=(1-\epsilon)\beta R^2/2$. Remove $q_{n+1-i}$ for $i\in U$ and add $q_{n+i}$ for $i\in V$. Since a set of $k$ positive integers has sum at least $k(k+1)/2$, the cardinalities are $O(R\sqrt\beta)$. Hence by (4) the cost is at most

$$
(1+O(K/R+1/\log P))\,2D'/R+O_B(bR\sqrt\beta)
 \le(1-\epsilon+o(1))\beta R,
$$

with the indicated smaller error for squarefree products. This use of the number of changes, in place of the length of the entire interval, is essential when $\beta$ is smaller than $b$. The initial allowance and any completion therefore fit, and distinct pairs give distinct products.

To count the pairs put $t=\pi/\sqrt{12(1-\delta)D'}$ with fixed $0<\delta<1$. Select each integer $1\le i\le K$ independently with probability $1/(1+e^{ti})$. The probability of a subset of sum $S$ is $e^{-tS}/Z$ with $Z=\prod_{i\le K}(1+e^{-ti})$. Since $t\to0$, $tK\to\infty$, Riemann sums give

$$
\log Z\sim\frac{\pi^2}{12t},\qquad
 \mathbb E S\sim\frac{\pi^2}{12t^2}=(1-\delta)D',\qquad
 \operatorname{Var} S=O(t^{-3}).
$$

For the mean integrate $x/(1+e^x)$ by parts, and for the variance sum $i^2e^{-ti}$. With probability $1-o(1)$ the sum is $(1-\delta+o(1))D'$ by Chebyshev's inequality. Thus the number $N$ of subsets with sum at most $D'$ satisfies

$$
\log N\ge(\pi\sqrt{(1-\delta)/3}+o(1))\sqrt{D'} .
$$

Grouping these subsets by cardinality and applying Cauchy–Schwarz gives at least $N^2/(K+1)$ ordered pairs of equal size. Let $\delta,\epsilon$ tend to zero after $R$ tends to infinity. This proves the lower bounds.

### Limits of the method.

The forest cost is computable from progression primes through $P$. The proof neither replaces it by a universal asymptotic constant nor shows that the more restrictive smoothness cost differs from it by $o(Rb)$. The equality of the two counts on the logarithmic scale at an arbitrary critical Carmichael cutoff remains open here.
