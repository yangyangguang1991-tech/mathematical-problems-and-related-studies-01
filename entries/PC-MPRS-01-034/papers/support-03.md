# A logarithmic bound for the least Carmichael number with a given length

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-034](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-034) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

The least Carmichael number with $R$ prime factors has logarithm within $O(R\log\log R/\log R)$ of the logarithm of the first primorial of length $R$. We also treat the minimum when all prime factors must occupy one prescribed reduced residue class. A lower bound for the excess follows by counting incompatible pairs of primes. The upper bound for cyclic numbers only uses classical sieve estimates.

## Statement

Let $p_i(m,a)$ be the $i$th prime in the reduced class $a\bmod m$, taking $m=1$ for the unrestricted case. Write

$$
P=p_R(m,a),\quad \Theta_R=\sum_{i\le R}\log p_i(m,a),
 \quad b_R=\frac{\log\log R}{\log R},\quad F(m)=\frac m{\varphi(m)}.
$$

A positive integer $n$ is cyclic if $(n,\varphi(n))=1$. Equivalently $n$ is squarefree and no two distinct prime divisors $q,p$ have $q\mid p-1$. Let $C_R$ and $S_R$ be the least cyclic and the least Carmichael number, respectively, with exactly $R$ prime factors, all in the specified class. This notation for minima is local. In particular $S_R$ for $m=1$ is [A006931](https://oeis.org/A006931). The related [A135717](https://oeis.org/A135717) counts prime factors along the list of Carmichael numbers.

**Theorem.** Fix $B>0$. Uniformly for $m\le(\log R)^B$ and reduced $a$, both minima exist for all sufficiently large $R$, and for some $K=K(B)>0$,

$$
\frac{\sqrt P}{(\log P)^K}\ll_B
 \log C_R-\Theta_R\le\log S_R-\Theta_R\ll_B R b_R F(m).
$$

Korselt's criterion gives the middle inequality. The last estimate for $S_R$ uses the prime character bound of [Kohlmeyer, Kruer, Howe and Huffman](https://github.com/JENW1N/erdos1057-lean/blob/fd7bc2cac0e0518406be9eb6f07b29cb5239b0e3/standalone/Challenge.lean#L354508) with their [zero-free theorem](https://github.com/JENW1N/erdos1057-lean/blob/fd7bc2cac0e0518406be9eb6f07b29cb5239b0e3/standalone/Challenge.lean#L354470), and a smooth-prime supply specified below. Throughout, implied constants may depend on $B$. Siegel–Walfisz gives
$P\sim\varphi(m)R\log R$ uniformly. Since $F(m)\ll1+\log(2m)$, $b_RF(m)=o(1)$.

## A sieve for the core

Set $y=R/(\log R)^3$. Call a prime admissible here if it lies in the given class, is larger than $y$ and has predecessor with prime factors at most $y$. Every product of distinct such primes is cyclic. For $y\le t\le2P$, let $E(t)$ count primes $p\le t$ in the class with $p-1$ divisible by a prime $q>y$. We claim

$$
E(t)\ll\frac{t F(m)^2}{m(\log y)^2}\log(2t/y). \tag{S}
$$

Write $p=jq+1$ and $g=(a-1,m)$. Then $(j,m)=g$ since $q>y>m$. With $j=gl$ and $M=m/g$, $q$ is confined to one reduced residue class modulo $M$. Put $T=t/(jM)=t/(lm)$. Here $T\ge y/m$ and $j\le2P/y$ is at most a fixed power of $\log R$. On the progression $q=q_0+Mv$, the variable $v$ runs through an interval of length at most $T+1$. For each prime $s\nmid2ml$, the conditions that $q$ and $jq+1$ are prime exclude two distinct classes of $v\bmod s$ when $s<y$.

For clarity we derive the uniform upper bound. Take $Z=T^{1/12}<y$, and use squarefree $d\le Z$ coprime to $2ml$. Write $f(d)=2^{\omega(d)}/d$, $g_1(d)=\prod_{s\mid d}2/(s-2)$ and $G=\sum_d g_1(d)$. Choose real weights by

$$
\sum_{d:\ e\mid d}\lambda_d f(d)=\mu(e)g_1(e)/G,
$$

where $\mu$ is the Möbius function. Inversion gives $\lambda_1=1$ and $|\lambda_d|\le g_1(d)/f(d)\le d$, using $\sum_{e:\,d\mid e}g_1(e)\le g_1(d)G$. Sum the square of $\sum_{d\mid q(jq+1)}\lambda_d$ over the progression. It is one for a prime pair under consideration. The identity $1/f((d,e))=\sum_{v\mid(d,e)}1/g_1(v)$ diagonalizes the main term to at most $(T+1)/G$. The rounding cost is
$O(\sum_{d,e\le Z}de\,2^{\omega([d,e])})=O(Z^6)$.
Expand $\prod_{s\le Z^{1/8},\,s\nmid2ml}(1+g_1(s))$ and normalize by that product. A prime is present with probability $2/s$, so the mean logarithm of a selected product is at most $(1/4+o(1))\log Z$. At least half the mass is included in $G$. Since $1-2/s\le(1-1/s)^2$, Mertens' theorem gives

$$
G\gg\left(\frac{\log Z}{F(2ml)}\right)^2.
$$

Thus the count for this $l$ is $O(TF(m)^2F(l)^2/(\log y)^2)$, as $\log T\asymp\log y$. Summing proves (S). Indeed $\sum_{l\le x}F(l)^2/l\ll\log(2x)$ by expanding $F(l)^2=\prod_{s\mid l}(1+O(1/s))$ and summing over squarefree divisors, using $\prod_s(1+O(1/s^2))\ll1$.

Consequently

$$
E(2P)+\int_y^{2P}E(t)\,\frac{dt}t\ll R b_RF(m).
$$

The integral is the sum of $\log(2P/p)$ over these exceptional primes. Primes $p\le y$ cost at most $\pi(y)\log(2P)=O(y)$ by the same measure. There are $(2+o(1))R$ primes in the progression up to $2P$, hence more than $R$ admissible ones. Taking the first $R$ and replacing each missing prime through $P$ by one at most $2P$ proves the cyclic upper bound.

## Completing the core

Take $Y=y^{200}$. There are $N\ge Y^{1-1/250}$ primes of the given class in $(\sqrt Y,Y]$ whose predecessors are $y$-smooth. Indeed the prime estimate in the local proof of [PC-MPRS-01-019](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-019) applies at fixed exponent $1/200$ and permits $m\le(\log Y)^B$. That estimate uses [Hughes, Theorem 5](https://arxiv.org/pdf/2612.15815v1#page=2). For $m=1$ one may instead use the [wide interval estimate](https://github.com/JENW1N/erdos1057-lean/blob/fd7bc2cac0e0518406be9eb6f07b29cb5239b0e3/standalone/Challenge.lean#L356078) at $x=Y/33$ with $d=1/200$ and $\sigma<1/250$.

Let $L$ be the least common multiple of the predecessors of the entire pool and all admissible primes through $2P$. Thus $\log L\le\pi(y)\log Y=O(y)$ and $(L,m)=g$. The latter identity holds because every predecessor has the same gcd with $m$. Use [PC-MPRS-01-022](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-022), included locally. All possible auxiliary primes have the required gcd. With

$$
h=\lceil12\log Y\rceil,\quad D=LY^{2h},\quad
 r=\lceil12(\log D+\log Y)\rceil
$$

we have $\log D=O(y)\le Y^{1/180}$ for large $R$, $m\le Y^{1/250}$ and $r=O(y)<N/2$. Fix the pairs and enlarged modulus $L'$. Exclude from the admissible primes through $2P$ those dividing $L'$. Since $L$ is $y$-smooth, these extra exclusions number at most $2h\log Y/\log y=O(\log R)$.

Let $T$ be the product of the first $R-r-h$ remaining admissible primes. It is a unit modulo $L'$ and its primes are disjoint from the pool and pairs since $2P<\sqrt Y$. The target $T^{-1}$ is compatible because $a\equiv1\bmod g$. Choose the $r+h$ completing primes. The result is squarefree, composite and one modulo $L'$, and every predecessor divides $L'$. It is therefore a Carmichael number. Comparing the core with the first $R$ progression primes costs at most the preceding integral and small-prime bound plus $O((\log R)^2)$ for the extra exclusions. More explicitly, first take $R$ remaining admissible primes and then drop the last $r+h$. The completing factors add at most $(r+h)\log Y=O(y\log R)=o(Rb_R)$. This proves the upper estimate.

## An excess forced by incompatible pairs

For a product of $R$ distinct progression primes, its logarithmic excess over $\Theta_R$ equals

$$
\sum_{\substack{p\le P\\p\ {\rm omitted}}}\log(P/p)
 +\sum_{\substack{p>P\\p\ {\rm used}}}\log(p/P),
$$

where $p$ in both sums lies in the prescribed class. Use the [Bombieri–Vinogradov theorem](https://ford126.web.illinois.edu/sieve2023.pdf#page=35) with log saving $A=2B+6$. Choose $K_0$ sufficiently large that all moduli $mq$ with $Q<q\le2Q$, $Q=\sqrt P/(\log P)^{K_0}$, lie in the permitted range at $P/2$. Siegel–Walfisz gives $\asymp Q/(\varphi(m)\log P)$ primes $q$ there in the class $a\bmod m$.

For each such $q$ the requirements $p\equiv a\bmod m$, $p\equiv1\bmod q$ give one reduced class modulo $mq$. Except for $O(\varphi(m)Q/(\log P)^{A-1})$ values of $q$, there are $\gg P/(\varphi(m)Q\log P)$ such primes $p\le P/2$. Indeed the main term has this order, and each failure costs at least a fixed fraction of it out of a total error $O(P/(\log P)^A)$. This exceptional count is negligible relative to the displayed number of $q$.

For each good $q$, a cyclic product either omits $q$ at cost $\gg\log P$, or omits every associated $p$, each at cost at least $\log2$. The number of associated primes is much larger than $\log P$. A prime $p$ can occur in this role for at most two $q$ since $Q^3>P$, and can be charged once more as an omitted $q$. Summing gives excess $\gg Q/\varphi(m)$, as claimed.

## Consequences for the unrestricted problem

Now $m=1$. In the notation of [J. Webster and S. Webster, Corollary 3.8](https://arxiv.org/pdf/2611.21013v1#page=7) and [Conjecture 3.9](https://arxiv.org/pdf/2611.21013v1#page=8), the theorem gives $\beta^*=0$. If $q$ is the first endpoint for which $(q/2,q]$ contains $R$ primes and $U(R)$ is their product, then $q\sim2P$. The prime number theorem with classical error implies $R\log P-\vartheta(P)=(1+o(1))R$ by partial summation. Therefore

$$
\log U(R)\ge R\log(q/2)=\vartheta(P)+(1+o(1))R.
$$

Hence $S_R<U(R)$ for every sufficiently large $R$. No explicit threshold is obtained, so this does not verify the conjecture for every $R\ge3$.

For $T=C_R$ or $S_R$ let $z$ be its smallest prime factor. Then

$$
\frac{\log R}{\log\log R}\ll z\ll R=o(P).
$$

If $z\le\log R$, Siegel–Walfisz gives $\gg R/z$ primes at most $P/2$ equal to one modulo $z$. All are omitted by cyclicity, each at cost at least $\log2$. The excess bound gives the stated lower estimate, which is automatic for larger $z$. If $z>HR$ for a large fixed $H$, all primes through $HR$ are omitted, costing at least $\pi(HR)\log(P/(HR))=(H+o(1))Rb_R$. This contradicts the upper estimate for $H$ sufficiently large. These bounds give the first two assertions of [Conjecture 6.1](https://arxiv.org/pdf/2611.21013v1#page=20). Whether the two smallest prime factors agree eventually is left open.
