# Feasible prime factor counts in each unit class

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-039](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-039) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

One congruence characterizes the possible quotas for each reduced residue class, with a specified product of prime factors dividing the modulus. We prove sufficiency uniformly for moduli bounded by any fixed power of the logarithm of the length. For fixed modulus the leading count has an error linear in the length.

## The criterion

Fix an integer $m\ge1$ and a squarefree divisor $B$ of $m$, allowing $B=1$. Prescribe a nonnegative integer $R_a$ for each unit class $a\bmod m$. We require

$$
(N,m)=B,\quad
 \#\{p\mid N:p\equiv a\bmod m\}=R_a,\quad
 R=\omega(B)+\sum_a R_a .
$$

Here and below $p,q$ denote primes. Thus $B$ is exactly the product of the prime factors of the squarefree number $N$ that divide $m$. Set $\lambda(1)=1$ for Carmichael's function and put

$$
D_0=\operatorname{lcm}\left((m,\lambda(B)),\ \{(a-1,m):R_a>0\}\right).
$$

The necessary congruence is

$$
B\prod_a a^{R_a}\equiv1\bmod D_0. \tag{Q}
$$

Indeed $\lambda(B)$ and every indicated $(a-1,m)$ divide $N-1$ by Korselt's criterion. In particular $(B,D_0)=1$ is necessary.

**Theorem.** For every fixed $K>0$ and all sufficiently large $R$, uniformly for $m\le(\log R)^K$, condition (Q) suffices. For fixed $t>1$ and feasible data the number $C$ of such Carmichael numbers up to $R^{tR}$ satisfies

$$
\log C=(t-1)R\log R+O_{K,t}(R\log\log R).
$$

For fixed $m$ the remainder is $O_{m,t}(R)$. The statement allows zero quotas and a single occupied class. For $m=1$ the existence assertion is already [Larsen and Wright, Theorem 1](https://math.colgate.edu/~integers/aap15/aap15.pdf#page=1). [Larsen, pp. 5–6](https://arxiv.org/pdf/2504.09056v2#page=5) treats the residue of the product without prescribing exact quotas. The analytic inputs for the present construction are stated in the local notes. We give the prime estimate for a variable modulus in the appendix.

## Completion with the original modulus

Here is the construction used for sufficiency. Allow $m\le(\log R)^K$ with $K>0$ fixed, choose a fixed $T>1$, and set

$$
d=K+4,\qquad y=R/(\log R)^d,\qquad
 u>\max(200,2T+2),\quad Y=y^u
$$

with $u$ fixed. For fixed $m$ alone one may use $d=3$. Use the prescribed classes throughout, without replacing them by lifts. Denote by $a_*$ a class of largest quota. Its quota is at least $(R-\omega(B))/\varphi(m)\gg R/(\log R)^K$.

For every occurring class consider all its primes $y<p\le Y$ with $P^+(p-1)\le y$, where $P^+$ is the largest prime factor with $P^+(1)=1$. Call this collection $\mathcal P_a$. Each collection contains at least $Y^{1-1/250}$ primes above $\sqrt Y$ for all large $R$. For fixed $m$ this follows from the fixed-ratio progression estimate in the analytic supplement, with ratio $u$. For growing $m$ use the prime estimate of [PC-MPRS-01-019](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-019) at fixed exponent $1/u$ and modulus at most a fixed power of $\log Y$.

Let $L$ be the least common multiple of $\lambda(B)$ and the predecessors of all these primes in all occurring classes. It has the three properties

$$
P^+(L)\le y,\qquad \log L\le\pi(y)\log Y=O_u(y),\qquad
 (L,m)=D_0 .
$$

For the first two, $\lambda(B)\le B\le m<y$, and each full power in the least common multiple is at most $Y$. The third identity follows by taking the gcd with $m$ prime power by prime power. In particular it is unnecessary to require $\lambda(B)\mid m$. A prime of $B$ cannot divide $L$ under (Q).

Apply the exact-length theorem of [PC-MPRS-01-022](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-022) to the pool in class $a_*$ above $\sqrt Y$. For every auxiliary prime $q$ in this class, $(q-1,m)=(a_*-1,m)\mid D_0$. Write

$$
h=\lceil12\log Y\rceil,\quad D=LY^{2h},\quad
 r=\lceil12(\log D+\log Y)\rceil,\quad l=r+h .
$$

Indeed $(\log Y)^2=o(y)$, $\log D=O_u(y)\le Y^{1/180}$, $m\le Y^{1/250}$ and $r$ is below half the pool size for large $R$. Fix the pairs and enlarged modulus $L'$ once. Then $(L',m)=D_0$, $(L',B)=1$, and there are only $O_u(\log R)$ prime factors of $L'$ above $y$ since each of the $2h$ added predecessors contributes at most $\log Y/\log y$ of them. We have $l=O_u(y)=o(R_{a_*})$.

Choose a core of $n_a=R_a-l\mathbf1_{a=a_*}$ distinct primes per class from $\mathcal P_a$ through $R^T$, excluding all divisors of $L'$. Let $F$ be their product. Its primes lie below $\sqrt Y$, independently of the completion pool and pairs. By (Q),

$$
(BF)^{-1}\equiv a_*^l\bmod D_0 .
$$

Thus the unit target $(BF)^{-1}\bmod L'$ is compatible, even if $a_*$ itself is not one modulo $D_0$. The product theorem supplies exactly $l$ distinct completing primes of this class, accounting for at most $O_u(y\log R)$ in the logarithm. All primes of the resulting product have predecessor dividing $L'$. The product is one modulo $L'$, squarefree and composite. Hence it is Carmichael, has the prescribed gcd and quotas, and determines its core uniquely.

## Counts

Take $T>t$ and $x=R^t/2$. Each occurring class supplies at least $x/(\log R)^{O_{K,t}(1)}$ admissible core primes in $(x/2,x]$ by the last conclusion of the appendix with fixed exponent $1/(2t)$. Indeed $x^{1/(2t)}<y$, and the short interval there lies above $x/2$. The exclusions from $L'$ are negligible. Every selection fits since the logarithmic margin from the factor $1/2$ in $x$ is of order $R$ while $\log B+l\log Y=o(R)$. With $N_a$ available primes, use $\binom{N_a}{n_a}\ge(N_a/n_a)^{n_a}$ for positive $n_a$ and $\sum n_a=R-O(\log m+y)$. This gives the lower bound with error $O_{K,t}(R\log\log R)$.

For the upper bound take $\sigma=1+1/\log R$ and use

$$
C\le R^{tR\sigma}R^{-R}\prod_p(1+Rp^{-\sigma}).
$$

The primes at most $R$ contribute $O(R)$ to the logarithm by $\pi(R)\ll R/\log R$. For the other primes partial summation gives $\sum_{p>R}p^{-\sigma}=O(1)$ by substitution $v=\log p/\log R$. This proves the sharper upper bound as well.

### A prime measure on fixed intervals.

For fixed $m$, let $v(p)=\log p/\log R$. If $0<A<T$ and $c>0$ are fixed and $Z=R^{c+o(1)}$, then for every continuous $f$ on $[A,T]$,

$$
\sum_{\substack{R^A<p\le R^T,\ p\equiv a\bmod m\\P^+(p-1)\le Z}}
 \frac{f(v(p))}p
 \longrightarrow\frac1{\varphi(m)}\int_A^T f(v)\rho(v/c)\,\frac{dv}v . \tag{M}
$$

Here $\rho$ is Dickman's function. The fixed-ratio result in the analytic supplement gives the count through $x=R^v$ with cutoff $Z$, divided by $x/\log x$, as $\rho(v/c)/\varphi(m)+o(1)$ uniformly on the interval. To see uniformity, bracket $\log x/\log Z$ by a finite mesh of fixed ratios and use monotonicity in the cutoff and continuity of $\rho$. Partial summation for $f=1$ on each subinterval gives (M), since the endpoint terms are $O(1/\log R)$. Approximate continuous $f$ by step functions. The result also holds uniformly in a compact family in the supremum norm by a finite net.

### Fixed modulus.

Choose two compact intervals of positive length inside $(1,T)$, one strictly below $t$ and one strictly above. By (M) with $c=1$, in each occurring class the available primes on either interval of $v(p)$ have a reciprocal sum bounded below by a positive constant. The $O_u(\log R)$ exclusions and at most $R$ earlier choices cost $o(1)$ since the left endpoints exceed one.

Order the core slots by class. Aim for mean $(tR-R/\log R)/\sum n_a$, which tends to $t$. At a step where the current sum exceeds the target for the steps already taken, choose from the lower interval. Otherwise choose from the upper. The discrepancy stays bounded, since each increment points towards zero with bounded size. Thus every final core has $\log F=tR\log R-R+O(\log R)$, leaving room for $B$ and completion. The total reciprocal weight of ordered cores is at least $\exp(-O_{m,t}(R))$ by multiplying the per-step lower bounds. Since each ordered core weighs $1/F$, their number is at least $R^{tR}\exp(-O_{m,t}(R))$. At most $R!$ orders produce the same core. This proves the fixed-modulus assertion. A sharper expression at that scale is treated separately in [PC-MPRS-01-049](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-049).

## A larger cutoff with all free factors in one interval

Take fixed $K,A,J>0$ and keep $m\le(\log R)^K$. With $\log_j$ denoting the $j$th iterated logarithm, now put

$$
y=R/(\log R)^{K+4},\quad u=A\log_2 y/\log_3 y,\quad
 Y=y^u,\quad X_R=Y^R,\quad \xi=(\log Y)^{-J}.
$$

For data satisfying (Q) let $C^*$ count Carmichael numbers as above through $X_R$ with all prime factors outside $B$ in $((1-\xi)Y,Y]$. Uniformly,

$$
\log C^*=\log X_R-R\log R+O_{K,A,J}(R\log_2 R). \tag{G}
$$

In fact (3) below provides at least $Y(\log Y)^{-O_{K,A,J}(1)}$ primes with $y$-smooth predecessors in each required class in this interval. Form $L$ from their predecessors and $\lambda(B)$ as before. Split the pool of the largest quota into two sets differing in size by at most one. Reserve one for the product theorem. The pairs can also be taken in this interval. To see this, in the pairing argument use just the primes of this class in the interval as candidates for pairs. Their number is asymptotic to $\xi Y/(\varphi(m)\log Y)$ by the prime number theorem with its classical error and the nonprincipal character bound in the supplement. For every exceptional character the twisted sum over this interval remains $O(Y^{95/96}(\log Y+\log D))$ by orthogonality, giving a mean of $o(1)$. Thus the estimate for sampling pairs and the negligible collision probability persist. Keep the full interval above $\sqrt Y$ in the second moment bound.

Now $\log D=O(uy+(\log Y)^2)\le Y^{1/180}$ and $(\log Y)^2=o(y)$. With the previous choices of $r,h,l$ we have $l=O(uy)=o(R_{a_*})$. Exclude all paired primes and divisors of $L'$ from the core choices. This costs at most $2h+O(\log D)$ primes. Take each core from the unreserved sets, then complete it as before. The core is recoverable by the partition and the fixed list of pairs. The cutoff holds because $B\le Y^{\omega(B)}$. The binomial lower bound gives (G), since $(l+\omega(B))\log Y=o(R)$. For the upper bound ignore the residue restrictions and use

$$
C^*\le\frac{X_R}{R!}\left(\sum_{p\le X_R}\frac1p\right)^R ,
$$

together with Mertens' theorem and Stirling's formula.

## Appendix. Prime supply for growing moduli

For completeness we include the prime estimate from [PC-MPRS-01-019](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-019). In this appendix the symbols are local. Write $\log_j$ for the $j$th iterate of the natural logarithm. For fixed $A,B,J>0$ let $y\to\infty$, $u=A\log_2 y/\log_3 y$, $Y=y^u$, $\xi=(\log Y)^{-J}$, $1\le m\le(\log Y)^B$ and $(a,m)=1$. We use [Hughes, Theorems 3 and 5](https://arxiv.org/pdf/2612.15815v1#page=2) as described in the analytic supplement.
Put $T=\log Y$. We will prove that

$$
N=\#\{p\in((1-\xi)Y,Y]:p\equiv a\bmod m,\ P^+(p-1)\le y\}
 \ge YT^{-O_{A,B,J}(1)} . \tag{3}
$$

Here $p$ is prime and $P^+(v)$ is the largest prime factor with $P^+(1)=1$. Choose an integer $C>2(A+B+J)$ and then small fixed $\eta,\delta>0$ so that $\delta<1/8$ and

$$
A_0+B+J<C(1/2-\eta),\qquad A_0=A/(1-\delta).
$$

Let $d_C(v)$ count ordered factorizations into $C$ positive integers. Set $f(v)=d_C(v)\mathbf1_{P^+(v)\le y}$ and $w=T^F$, where $F$ is sufficiently large in terms of $C,B$. Use the presieved weight

$$
\Lambda_w(n)=\prod_{q\le w}\frac{q}{q-1}\mathbf1_{q\nmid n}
$$

with the product over primes. Write $\mathcal I=((1-\xi)Y,Y]$. Subtract Hughes's comparisons at the two endpoints, with shift $-1$ at each, to obtain

$$
\sum_{\substack{p\in\mathcal I\\p\equiv a\bmod m}}(\log p) f(p-1)
 =
 \sum_{\substack{n\in\mathcal I\\n\equiv a\bmod m}}\Lambda_w(n) f(n-1)
 +O_{A,B,J}(YT^{C(1/2+\eta)-1+o(1)}).
 \tag{4}
$$

We give the uniformity details. Put $g=(a-1,m)$, $M_0=m/g$, $b=(a-1)/g$. The indicator $v\equiv a-1\bmod m$ is

$$
\frac{\mathbf1_{g\mid v}}{\varphi(M_0)}
 \sum_{\chi\bmod M_0}\overline{\chi(b)}\chi(v/g),
$$

interpreted as zero for $g\nmid v$. This includes $M_0=1$. At $q^e\parallel g$ the required local factor on $v_q(v)=j$ is zero for $j<e$ and $\chi(q^{j-e})$ otherwise. If this factor is $H(j)$, write $H=(H+\mathbf1_{\{0\}})-\mathbf1_{\{0\}}$. Both summands before subtraction have modulus at most one and equal one at zero. Expanding at every $q\mid g$ expresses the indicator as a linear combination of multiplicative functions bounded by one with total coefficient norm at most $2^{\omega(g)}=T^{o(1)}$. This follows from $\omega(g)!\le g\le T^B$. Multiplying each function by $f$ allows the majorant $d_C$ in Theorem 5. In both comparisons keep exactly the same $y,f,w$ and residue indicator. The two logarithms are asymptotic to $T$, so choosing $F$ strictly above the required lower exponent makes $w$ admissible at both endpoints. These facts prove (4).

## A lower bound in the presieved model

Let $j=\lceil u/(1-\delta)\rceil$ and $d=(u-1/2)/j$. Choose an ordered list of $j$ primes $q_i$, allowing repetitions, so that

$$
\left|\sum_{i=1}^k\frac{\log q_i}{\log y}-kd\right|\le\delta/4
 \quad(1\le k\le j).
$$

At every stage the permitted exponent interval has length $\delta/2$ and lies in $[1-2\delta,1]$ for large $y$, because $d\to1-\delta$. Mertens' theorem bounds the sum of reciprocals over that interval below by some fixed $c_\delta>0$. With $Q=\prod_i q_i$, summing over ordered lists gives

$$
y^{u-3/4}\le Q\le y^{u-1/4},\qquad
 \sum_{\rm lists}1/Q\ge c_\delta^j.
$$

Choose any $v_2,\ldots,v_C\le y^{1/(10C)}$ coprime to $m$. Write $M=Q\prod_{i=2}^C v_i$ and $V=(Y-1)/M$. Thus $y^{3/20}\ll V\le y^{3/4}$, and $(M,m)=1$ since $q_i>y^{3/4}>m$. We require $1\le v_1\le V$ with $1+Mv_1\in\mathcal I$ and $n=1+Mv_1\equiv a\bmod m$. Uniformly,

$$
\sum_{v_1}\Lambda_w(1+Mv_1)\gg \xi V/m. \tag{5}
$$

Indeed $v_1$ lies in one class modulo $m$. Each $q\le w$ with $q\nmid mM$ excludes one further class modulo $q$. Other primes in the sieve are harmless. By the Chinese remainder theorem a selection with product $d'$ has $\xi Y/(Mmd')+O(1)$ solutions. Use the lower Bonferroni sum through the first odd integer $k\ge50\log_2 w$. The full product over the selected sieve primes is at least $\prod_{q\le w}(1-1/q)\gg1/\log w$. Its difference from the truncated sum is at most

$$
\frac{(\sum_{q\le w}1/q)^{k+1}}{(k+1)!}=o(1/\log w),
$$

by Mertens' theorem and Stirling's inequality. The rounding cost before normalization is $O((1+w)^k)=y^{o(1)}=o(\xi V/(m\log w))$. Multiplying by the normalizing product proves (5).

For $Z=y^{1/(10C)}$, inclusion-exclusion and the harmonic sum give

$$
\sum_{\substack{v\le Z\\(v,m)=1}}\frac1v
 =\frac{\varphi(m)}m\left(\log Z+\gamma+\sum_{q\mid m}\frac{\log q}{q-1}\right)
 +O(2^{\omega(m)}/Z)\ge T^{1-o(1)} .
$$

Here $\gamma$ is Euler's constant. Use $m/\varphi(m)\ll1+\log(2m)$ and $\log Z=T/(10Cu)=T^{1-o(1)}$. For a fixed $n$ counted by (5) the multiset of its predecessor's prime factors exceeding $y^{3/4}$ is exactly that of the $q_i$. The list has at most $j!$ orders, and the residual $C$-tuple has at most $d_C(n-1)$ choices by multiplying its first entry by $Q$. Every such $n-1$ is $y$-smooth. Consequently the model sum in (4) is bounded below by a constant times

$$
\frac{\xi Y}{m}\frac{c_\delta^j}{j!}T^{C-1-o(1)}
 \ge Y T^{C-1-B-J-A_0-o(1)} ,
$$

since $\log(j!)=(A_0+o(1))\log T$. This dominates the comparison error.

For positive integers $k$, $\sum_{n\le x}d_k(n)\le x(1+\log x)^{k-1}$ by summing over the first $k-1$ factors. Also $d_C^2\le d_{C^2}$ pointwise. At each prime, two ordered lists of $C$ exponents with equal total are the row and column sums of a nonnegative integral $C$ by $C$ matrix. Such a matrix can be made by matching the individual units in order, and its margins recover the lists. Applying Cauchy–Schwarz, the square of the weighted prime sum on $\mathcal I$ is at most $NT^2Y(1+T)^{C^2-1}$. This proves (3). The prime estimate uses only $y\to\infty$, $Y=y^u$, $m\le T^B$. Thus for any fixed $\sigma>0$, it also supplies at least $x(\log x)^{-O_{B,J}(1)}$ primes $p$ in $((1-(\log x)^{-J})x,x]$ in each reduced class modulo $m\le(\log x)^B$ with $P^+(p-1)\le x^\sigma$. Indeed take $A=1$ and solve $x=y^{\log_2 y/\log_3 y}$ for large $y$, possible by eventual increase and continuity. Then $y=x^{o(1)}$.
