# Logarithmic counts at fixed positive excess

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-034](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-034) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

The three counts for squarefree, cyclic and Carmichael numbers have a common logarithmic growth rate at any fixed positive excess. The squarefree rate is due to Webster and Webster. We also give an exponential bound on deviations of the prime-factor profile, allowing a prescribed reduced class whose modulus grows at most as a fixed power of the logarithm of the length.

## The rate and the profile

Fix $B>0$, let $R\to\infty$, $1\le m\le(\log R)^B$, $(a,m)=1$. Put $P=p_R(m,a)$ for the $R$th prime in this class and $\Theta_R=\sum_{i\le R}\log p_i(m,a)$. Let

$$
\log X=\Theta_R+\beta R+o(R),\qquad \beta>0\ \text{fixed}.
$$

Let $M_R,A_R,H_R$ count squarefree, cyclic and Carmichael numbers up to $X$, respectively, with exactly $R$ prime factors, all in this class. Cyclic means $(n,\varphi(n))=1$. Define

$$
g(s)=\frac{\sin(\pi/s)}{\pi/s},\qquad c(\beta)=\inf_{s>1}s(\beta-\log g(s)).
$$

**Theorem.** Uniformly under these hypotheses, with uniformity of the $o(R)$ understood,

$$
\log M_R\sim\log A_R\sim\log H_R\sim R c(\beta).
$$

Let $s$ minimize the expression for $c(\beta)$, $w=g(s)^s$ and $f(u)=w/(u^s+w)$ for $u>0$. For every fixed bounded continuous real $v$ on $(0,\infty)$ and $\epsilon>0$, the proportion in each family for which

$$
\left|\frac1R\sum_{p\mid n}v(p/P)-\int_0^\infty v(u) f(u)\,du\right|>\epsilon
$$

is at most $e^{-\delta R}$ for a constant $\delta>0$ and all large $R$. This also holds for the indicator of a fixed interval.

For $m=1$ the squarefree rate is [J. Webster and S. Webster, Theorem 3.11](https://arxiv.org/pdf/2611.21013v1#page=9). Their [Remark 3.17(c)](https://arxiv.org/pdf/2611.21013v1#page=13) asks about the effect of admissibility. Our cyclic conclusion concerns products of full length. Intermediate tree nodes have a separate analysis in [PC-MPRS-01-018](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-018). Only the Carmichael lower bound here uses the additional prime supply and character estimate of [PC-MPRS-01-015](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-015), whose proof is included locally.

## The squarefree upper bound

Use $p$ for progression primes. By Siegel–Walfisz and partial summation,

$$
P\sim\varphi(m)R\log R,\qquad
 \Theta_R=R(\log P-1)+o(R),\qquad
 \#\{p:p/P\in I\}=(|I|+o(1))R
$$

for every bounded interval $I\subset(0,\infty)$. The estimates extend to Riemann sums dominated near zero by $O(1+|\log u|)$ and near infinity by $O(u^{-\sigma})$ for fixed $\sigma>1$, with an integrable, piecewise continuous function on each compact subinterval. Indeed primes below $\sqrt P$ contribute $o(R)$ even with a factor $\log P$. On dyadic intervals $[U,2U]$ above $\sqrt P$ the count is $O(U/(\varphi(m)\log U))$, uniformly by the same theorem with a larger fixed logarithmic exponent. The resulting tails after division by $R$ are summable.

For any $s>1$, use $w=g(s)^s$. A product estimate gives

$$
M_R\le X^s(wP^s)^{-R}\prod_p(1+w(P/p)^s).
$$

The normalized logarithm of the Euler product tends to

$$
\int_0^\infty\log(1+wu^{-s})\,du
 =s\int_0^\infty\frac{w}{u^s+w}\,du=s w^{1/s}/g(s)=s
$$

by integration by parts and the beta integral. This proves the upper bound. For $\beta=0$ the same upper argument gives $\log(1+M_R)=o(R)$, since $-s\log g(s)\to0$ as $s\to\infty$.

## Lower bounds

The minimum for positive $\beta$ is attained since both endpoint limits are infinite. It is unique since
$(s\log g(s))''=(1-(\pi/s)^2/\sin^2(\pi/s))/s<0$.
For the minimizer and $H(x)=-x\log x-(1-x)\log(1-x)$, continuously extended at 0 and 1,

$$
\int f=1,\qquad\int f\log u=\beta-1,\qquad \int H(f)=c(\beta)
$$

over $(0,\infty)$. Indeed differentiation along $w=g(s)^s$ in the preceding log integral gives $1=(\log w)'-\int f\log u$, and $(\log w)'=\beta$ at the minimum. The tails remain integrable upon differentiation in a small neighborhood of $s>1$. Use $H(f)=\log(1+wu^{-s})-f\log w+sf\log u$ for the entropy identity.

Apply these identities first with $0<\beta'<\beta$. Given $\epsilon>0$, truncate the minimizing profile to $[\lambda,U]$ with $0<\lambda<1<2<U$ and restore the missing mass by a constant increase on $[1,2]$. This is possible since $f$ stays strictly between zero and one there. The lost mass, logarithmic moment and entropy tend to zero with the two tails. Use a finite mesh of intervals $I_i$ and the average $f_i$ of the corrected profile on each. We may arrange

$$
\sum_i|I_i|f_i=1,\quad
 \sum_i|I_i|f_i\log(\sup I_i)<\beta-1,\quad
 \sum_i|I_i|H(f_i)>c(\beta')-\epsilon .
$$

The strict moment margin permits upper endpoints, and concavity controls the entropy.

Use the sieve and completion construction in [PC-MPRS-01-015](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-015) with $y=R/(\log R)^3$. In the sieve replace $2P$ by $\max(2,U)P$. All bounds there remain valid with constants depending on $U$, since the estimates use $j\ll_U P/y$ and $\log(UP)\sim\log P$. Include all admissible predecessors through this enlarged cutoff in the least common multiple. In each interval $(|I_i|+o(1))R$ primes remain after requiring $p>y$, $P^+(p-1)\le y$, where $P^+$ denotes the largest prime factor. This uses $b_R F(m)=o(1)$ in that proof. All subsets are cyclic. Choose $(|I_i|f_i+o(1))R$ primes per interval, rounding to a total of $R$ by adjusting one interval with $0<f_i<1$. The strict margin puts the product below $X$ and Stirling's formula gives at least
$\exp((c(\beta')-\epsilon-o(1))R)$ distinct choices.

For the Carmichael family fix the auxiliary pairs and enlarged modulus in advance. Their additional exclusions cost $O_U(\log R)$ primes. Choose a total of $R-r-h$ core primes instead, where $r+h=O_U(y)$ is the completion length. This changes the normalized frequencies by $o(1)$. Every core is a unit, and the inverse target is compatible since $a\equiv1\bmod (a-1,m)$. The completion from [PC-MPRS-01-022](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-022) adds $O_U(y\log R)=o(R)$ to the logarithm, within the strict margin. All its primes exceed $UP$, so the resulting Carmichael numbers recover their cores. Finally $c$ is finite and concave as an infimum of affine functions, hence continuous on the positive axis. Let $\epsilon\downarrow0$ and $\beta'\uparrow\beta$.

## Deviation bound

Use the minimizer at $\beta$. Weight each squarefree product by $\exp(t\sum_{p\mid n}v(p/P))$. In the upper bound insert $e^{tv(p/P)}$ in the second term of each Euler factor. The change in normalized logarithm tends to

$$
J(t)=\int_0^\infty\log\bigl(1+f(u)(e^{tv(u)}-1)\bigr)\,du.
$$

The same tail estimates apply. For $|t|\le1$ the first two derivatives of the integrand are bounded in modulus by a constant depending only on $\|v\|_\infty$ times $f(u)$. Hence $J(t)=t\int vf+O_v(t^2)$. For the upper tail take sufficiently small fixed $t>0$, gaining $t\epsilon-O_v(t^2)>0$ in the exponent. For the lower tail use $-t$. Dividing by the lower count for each family absorbs the $o(R)$ errors and proves the assertion.
