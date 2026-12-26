# Two-term logarithmic asymptotics and a limit law for exact lengths

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-034](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-034) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

We count Carmichael numbers with prescribed prime factor counts in reduced residue classes. For fixed modulus we obtain a linear correction to the leading logarithmic term, also after weighting the prime factors by a continuous function of their logarithmic sizes and residues. The weighted estimate yields a large deviation principle for the empirical distribution, including convergence of first moments.

## 1. The weighted count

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

We assume (Q), keep $m$ fixed and let $R\to\infty$. The local proof of [PC-MPRS-01-032](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-032) establishes sufficiency. Its construction uses the character estimate of Kohlmeyer, Kruer, Howe and Huffman and a consequence of [Hughes, Theorem 3](https://arxiv.org/pdf/2612.15815v1#page=2) for fixed progressions. See the analytic supplement for the precise external inputs. For $m=B=1$ there is a single unit class and the count is unrestricted apart from length and size. For the related fixed-proportion question see [Granville and Pomerance, Conjecture 2b](https://math.dartmouth.edu/~carlp/PDF/paper125.pdf#page=4) and [PC-MPRS-01-034](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-034).

Write $U=(\mathbb Z/m\mathbb Z)^\times$, $r=R-\omega(B)$, $\alpha_a=R_a/r$ and $\mathcal H(\alpha)=-\sum_a\alpha_a\log\alpha_a$ with $0\log0=0$. Let $L=\log R$, $v(p)=\log p/L$, $X=R^{tR}$. For a continuous real function $g$ on $[0,\infty)\times U$ with $|g(v,a)|\le C_g(1+v)$ put

$$
Z_g=\sum_N\exp\left(\sum_{p\mid N/B}g(v(p),p\bmod m)\right),
$$

where the outer sum is over the specified Carmichael numbers at most $X$. Write $g_p=g(v(p),p\bmod m)$. For Dickman's function $\rho$ put

$$
I_a(s,g)=\int_1^\infty e^{sv+g(v,a)}\rho(v)\frac{dv}{v},\qquad
 F(\alpha,t,g)=\min_{s\in\mathbb R}\left(\sum_a\alpha_a\log I_a(s,g)-st\right).
$$

**Theorem.** Uniformly over feasible data at fixed $m,g$ and $t$ in any compact subinterval of $(1,\infty)$,

$$
\log Z_g=(t-1)RL+
 R\left(1+\mathcal H(\alpha)-\log\varphi(m)+F(\alpha,t,g)\right)+o(R). \tag{2}
$$

The minimizer exists and is unique. Indeed $\rho=1$ on $[0,1]$ and $v\rho(v)=\int_{v-1}^v\rho(w)\,dw$ for $v>1$, so by monotonicity $\rho(v)\le1/\lfloor v\rfloor!$. All exponential moments exist. The derivative of each log integral is a mean strictly increasing from one to infinity. Its derivative is a strictly positive variance, and the limits follow by comparing the mass of separated intervals against the tail on the disfavored side under exponential tilting. Hence the minimizing $s$ stays bounded on the indicated parameter sets and depends continuously on them.

For $g=0$ write $I(s)=I_a(s,0)$ and $I'(s_t)=tI(s_t)$. The linear coefficient in (2) becomes

$$
1+\mathcal H(\alpha)-\log\varphi(m)+\log I(s_t)-s_t t.
$$

If $t$ varies with $R$, it is essential to keep its actual value in the leading term. In proving uniformity we may pass to a subsequence where $\alpha$ and $t$ converge and $B$ is fixed. We retain $\alpha,t$ for the moving quantities.

## 2. The smooth part of the prime measure

### A prime measure on fixed intervals.

For fixed $m$, let $v(p)=\log p/\log R$. If $0<A<T$ and $c>0$ are fixed and $Z=R^{c+o(1)}$, then for every continuous $f$ on $[A,T]$,

$$
\sum_{\substack{R^A<p\le R^T,\ p\equiv a\bmod m\\P^+(p-1)\le Z}}
 \frac{f(v(p))}p
 \longrightarrow\frac1{\varphi(m)}\int_A^T f(v)\rho(v/c)\,\frac{dv}v . \tag{M}
$$

Here $\rho$ is Dickman's function. For ratios at most one the ordinary prime number theorem in a fixed progression suffices. For larger ratios the fixed-ratio result in the analytic supplement gives the count through $x=R^v$ with cutoff $Z$, divided by $x/\log x$, as $\rho(v/c)/\varphi(m)+o(1)$ uniformly on the interval. To see uniformity, bracket $\log x/\log Z$ by a finite mesh of fixed ratios and use monotonicity in the cutoff and continuity of $\rho$. Partial summation for $f=1$ on each subinterval gives (M), since the endpoint terms are $O(1/\log R)$. Approximate continuous $f$ by step functions. The result also holds uniformly in a compact family in the supremum norm by a finite net.

We need uniform control beyond a compact interval. For $1\le c\le2$, $Z=R^c$ and fixed $s$ put $\sigma=1-s/L$. Then

$$
\lim_{T\to\infty}\limsup_{R\to\infty}\sup_{1\le c\le2}
 \sum_{\substack{p>R^T\\P^+(p-1)\le Z}}p^{-\sigma}=0 . \tag{3}
$$

By Mertens' theorem and partial summation we have

$$
\prod_{q\le Z}(1-q^{-\sigma})^{-1}=O_s(L),\qquad
 \sum_{q\le Z}|q^{-\sigma}-q^{-1}|\ll_s L^{-1}\sum_{q\le Z}\frac{\log q}q=O_s(1).
$$

The second estimate bounds the change in the logarithm of the first product from exponent one. The contribution of predecessors divisible by any power $q^e>Z^2$ is $O_s(LZ^{1-2\sigma})=o(1)$ by using the first such power for each $q\le Z$ and summing over the smooth cofactor.

In a dyadic interval $V<p\le2V$, write $u=\log V/L$ and $k=\lfloor\log V/(4\log Z)\rfloor$. For every remaining predecessor, choose successively $k$ prime powers dividing the current integer, dividing each out in turn. An option $q^e$ receives weight $\log q$ for every possible positive exponent. Hence the total weight of the options at each step is the logarithm of the current integer, at least $(\log V)/3$, since the product $d$ removed is at most $\sqrt V$. For fixed ordered choices, Brun–Titchmarsh gives $O(V/(\varphi(d)\log V))$ possible primes in the progression one modulo $d$. Repetition is allowed and $\varphi(d)\ge\prod\varphi(q^e)$. Summing the products of the weights, using $\sum_{q\le Z,e\ge1}(\log q)/\varphi(q^e)\ll\log Z$, bounds the number of such primes by

$$
\frac{C V}{\log V}(C_0/u)^k .
$$

For $u$ large, $k\ge u/9$. After inserting $p^{-\sigma}$ the dyadic sum is bounded by a constant times the sum of $e^{|s|u}(C_0/u)^{u/9}/(uL)$ at mesh $\log 2/L$. This positive eventually decreasing integrable majorant proves (3). Increasing $s$ by $C_g$ accommodates $e^{g_p}$.

## 3. A bound for the large factors of the predecessors

For fixed $0<\epsilon<1$ put $Z=R^{1+\epsilon}$, $\Delta=L^{-1/2}$ and

$$
h(p)=\prod_{\substack{q^e\parallel p-1\\ q>Z}}q^e .
$$

The number of Carmichael products $N$ with $R$ factors through $X$ such that $\prod_{p\mid N}h(p)\ge R^{\Delta R}$ is at most

$$
\exp\big((t-1)RL-c_\epsilon R\sqrt L\big) \tag{4}
$$

for sufficiently large $R$. Constants can depend on the compact range for $t$. No quota restrictions are needed. We give the three estimates.

### Repeated powers.

Order the primes arbitrarily and let $H_i$ be the least common multiple of the first $i$ values of $h$, with $H_0=1$. Write $d_i=(H_{i-1},h(p_i))$. Then $\prod d_i=\prod h(p)/H_R$ for every order. Suppose this ratio is at least $R^{\Delta R/2}$. Choose $0<\eta<\epsilon/(1+\epsilon)$ and $\tau=1+1/L$. For a prefix with product at most $X$, write $H=H_{i-1}$. We have

$$
\sum_p p^{-\tau}(H,h(p))^\eta
 \le\sum_{d\mid H} d^\eta\sum_{j\ge1}(1+jd)^{-\tau}
 \ll L\prod_{q\mid H}(1-q^{-1+\eta})^{-1}\ll L.
$$

Indeed $H\le X$ has $O(R)$ prime factors above $Z$ and $RZ^{-1+\eta}=o(1)$. Keep the prefix bound at every step and sum iteratively. All $R!$ orders qualify, so the count is at most $X^\tau(CL)^R/(R!R^{\eta\Delta R/2})$. Its logarithm is at most $(t-1)RL-\eta R\sqrt L/2+O(R\log L)$.

### A very large prime.

If $p\ge R^{\Delta R/8}$, put $F=N/p\le XR^{-\Delta R/8}$. Then $p-1\mid F-1$. For fixed $F>1$ there are at most $\exp(O(R))$ choices. For primes at most $\sqrt R$ the exponents of $F-1$ are $O(RL)$, giving logarithmic cost $O(\sqrt R\log R)$. The remaining exponents sum to $O(\log X/\log R)=O(R)$ and $e+1\le2^e$. The number of possible $F$ is bounded by

$$
XR^{-\Delta R/8}\frac{(\sum_{p\le X}1/p)^{R-1}}{(R-1)!}.
$$

The sum over primes is $O(L)$, giving (4) in this case.

### A large least common multiple.

Otherwise $H_R\ge R^{\Delta R/2}$. Assign every full prime power of $H_R$ to a single predecessor containing it. The logarithm to base $R$ of the weight assigned to a position is less than $\Delta R/8$. Select nonempty positions until the sum $W$ of their logarithmic weights first reaches $\Delta R/8$. With $k$ selected positions and $T_0$ their prime product we have

$$
w_*=\max(\Delta R/8,(1+\epsilon)k)\le W<\Delta R/4,\qquad T_0\ge R^W .
$$

Let $F=N/T_0$. The unselected assignments give $\lambda(F)\ge R^{\Delta R/4}$. Since $FT_0\equiv1\bmod\lambda(F)$, for fixed $F$ there is at most one class for $T_0$ modulo $\lambda(F)$. Whenever a solution exists, $X/F\ge R^{w_*}$, so the number of choices is at most $2X/(FR^{w_*})$. Sum over $F$ using its $R-k$ distinct factors. The count for this $k$ is at most

$$
\frac{2X(CL)^{R-k}}{R^{w_*}(R-k)!}.
$$

No assignment has to be encoded since $F$ and $T_0$ determine $N$. Use $R!/(R-k)!\le R^k$ and $w_*-k\ge\epsilon\Delta R/(8(1+\epsilon))$. Summing over $k$ proves (4).

## 4. Matching bounds for the weighted count

### Upper bound.

Each product weight is at most $\exp(C_g(1+t)R)$, so (4) is negligible on the scale of (2). For all other products take fixed $s$, $\sigma=1-s/L$, $D>|s|+C_g+1$ and use individual weights

$$
w_p=p^{-\sigma}e^{g_p}h(p)^{-D/L}.
$$

Their product over free primes is at least $X^{-\sigma}\exp(\sum g_p-D\Delta R)$. At most $\pi(R)+\Delta R/(1+\epsilon)=O(R/\sqrt L)$ free positions have $p\le R$ or $h(p)>1$. The sum of possible weights at one such position is $O_{s,g}(L^2)$. Indeed decompose $p-1=d h(p)$, bound the smooth $d$ by the Euler product at exponent $1-(s+C_g)/L$, and sum $h^{-1-1/L}$ over all integers $h\ge1$.

At every other position of class $a$ the sum of weights tends by (M) and (3) to

$$
J_{a,\epsilon}=\frac1{\varphi(m)}
 \int_1^\infty e^{sv+g(v,a)}\rho(v/(1+\epsilon))\frac{dv}{v}>0.
$$

After factoring out the ordinary sums in each class, the remaining cost is at most

$$
\sum_{j\le O(R/\sqrt L)}\binom Rj(C_{s,g,m,\epsilon}L^2)^j=e^{o(R)}
$$

by $\binom Rj\le(eR/j)^j$. Each actual product is counted in $\prod R_a!$ orders of its labeled slots. Dropping distinctness when summing the weights gives an upper estimate, with

$$
\sum_a\log R_a!=RL-R-R\mathcal H(\alpha)+o(R)
$$

by Stirling's formula. Multiply back by $X^\sigma e^{D\Delta R}$, take the limit along the subsequence, and let $\epsilon\downarrow0$. Dominated convergence follows from the factorial bound with argument $v/2$. Taking $s$ to be the minimizing value for the limiting parameters proves the upper estimate in (2).

### Lower bound.

Fix $1<A<\lim t<T$. Use the construction in [PC-MPRS-01-032](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-032) at fixed modulus and $y=R/L^3$. It reserves $l=O_T(y)$ completing primes in a class $a_*$ of highest quota and produces a modulus $L'$ divisible by $\lambda(B)$. Take $n_a=R_a-l\mathbf1_{a=a_*}$. In class $a$ use core primes $R^A<p\le R^T$ with $P^+(p-1)\le y$, excluding divisors of $L'$. These exclusions cost $O_T(L)$ primes in this interval. Every such core of distinct primes has a completion of logarithmic size $O_T(R/L^2)$. The original core can be recovered, since the completing primes are all above $R^T$. They have $v(p)=O_T(1)$.

Let $S_a(s)$ be the sum of $p^{-1+s/L}e^{g_p}$ over the available core primes. By (M) the sums and their first two derivatives converge uniformly on compact intervals to the corresponding integrals on $[A,T]$ divided by $\varphi(m)$. Choose $s_R$ by

$$
\sum_a n_a\frac{S'_a(s_R)}{S_a(s_R)}=tR-R/L^2.
$$

The limiting normalized left side, as a function of $s$, is strictly increasing from $A$ to $T$. Bracketing its root for the limiting target proves existence for large $R$ and convergence to the corresponding truncated minimizer.

Draw the slots in a fixed class order without replacement, with probabilities proportional to the summands at $s_R$. At most $O(R^{1-A})$ of a class sum has been removed before any draw. Each conditional mean of $v(p)$ thus differs from its initial mean by $O(R^{1-A})$. The total drift is $o(R/L^2)$, and the sum of the centered martingale differences has second moment $O(R)$ by orthogonality and boundedness. Chebyshev's inequality shows that with probability tending to one the core product $F_0$ satisfies

$$
tRL-3R/(2L)\le\log F_0\le tRL-R/(2L).
$$

This leaves room for $B$ and the completion. Each such ordered outcome has probability at most

$$
\frac{\exp(-tRL+s_RtR+\sum_{\rm core}g_p+o(R))}
 {\prod_a S_a(s_R)^{n_a}},
$$

because the cumulative logarithmic loss in the denominators is $O(R^{2-A})=o(R)$. Summing and rearranging gives

$$
Z_g\ge e^{tRL-s_RtR-o(R)}
 \prod_a\frac{S_a(s_R)^{n_a}}{n_a!}.
$$

Here we fix one completion per core and its weight is at least $e^{-O(l)}$. Replacing the factorials by $R_a!$ affects the logarithm by $O(lL)=o(R)$. We obtain the lower estimate with the integrals truncated to $[A,T]$. Finally take $A\downarrow1$ and $T\to\infty$. The integrals and derivatives converge locally uniformly by factorial decay, so bracketing again gives convergence of the minimizers. This finishes (2).

## 5. Deviations of the joint empirical distribution

For background on the Gärtner–Ellis argument and Sanov's theorem for independent samples see [H. Touchette, p. 13](https://arxiv.org/pdf/0804.0327#page=13) and [p. 26](https://arxiv.org/pdf/0804.0327#page=26). Here the prime factors are dependent. We derive the deviation bounds directly from (2).

Assume $\alpha\to\beta$ and $t\to t_0>1$. Choose $N$ uniformly from the count at $g=0$. Set

$$
\nu_R=\frac1r\sum_{p\mid N/B}\delta_{(v(p),p\bmod m)},\qquad
 \pi(dv)=\mathbf1_{v\ge1}\frac{e^{s_{t_0}v}\rho(v)}{vI(s_{t_0})}\,dv.
$$

Use the space of probabilities of finite first moment with the topology of integration against continuous functions of at most linear growth. This is weak convergence together with convergence of first moments, by truncation. With speed $R$ the good rate function is

$$
J(\nu)=
 \begin{cases}
 D(\nu\Vert\pi\otimes\beta),&\nu_U=\beta,\quad\int v\,d\nu=t_0,\\
 +\infty,&\text{otherwise}.
 \end{cases} \tag{5}
$$

Here $\nu_U$ is the class marginal. Relative entropy is $\int f\log f\,d(\pi\otimes\beta)$ when the density $f$ exists and infinity otherwise. Thus for every closed set $E$ the limsup of $R^{-1}\log\Pr(\nu_R\in E)$ is at most $-\inf_E J$, and for every open set the liminf is at least that value. In particular the only zero is $\pi\otimes\beta$. The mean constraint in (5) is a consequence of the upper size cutoff and the precision of (2).

### The limiting transform and its dual.

Write $\nu(g)=\int g\,d\nu$. Since $r/R\to1$ and $\nu_R(v)\le tR/r$, we can replace $r$ by $R$ in the exponential at logarithmic cost $o(R)$. By (2),

$$
\Psi(g)=\lim R^{-1}\log\mathbb E e^{R\nu_R(g)}
 =\min_{z\in\mathbb R}\sum_{a:\beta_a>0}\beta_a
 \log\int e^{g(v,a)+z(v-t_0)}\,d\pi(v).
$$

For any finite list of test functions this is differentiable in the coefficients of a linear combination. The minimizing $z$ depends smoothly on the coefficients by the positive variance and differentiation under the integral.

We claim $J(\nu)=\sup_g(\nu(g)-\Psi(g))$. Tests depending only on the class or linear in $v$ give infinity if either constraint fails. Otherwise the change $g\mapsto g+z(v-t_0)$ leaves $\nu(g)$ unchanged, so the supremum reduces to a sum of the separate entropy variational formulas in the classes of positive mass. For clarity, for a probability $\mu$ on the size variable the supremum of $\mu(h)-\log\pi(e^h)$ is $D(\mu\Vert\pi)$. The upper bound follows from Jensen applied under $\mu$ to $e^h/(d\mu/d\pi)$ for finite entropy. For the reverse bound use the logarithm of the density truncated to $[-M,M]$, with $\log0=-\infty$. The exponential integrals tend to one by domination by $1+d\mu/d\pi$, while the truncated integrals of the logarithm approach the entropy since the negative part is integrable. In the singular case take $M$ times the indicator of a $\pi$-null set of positive $\mu$-mass. For each fixed $M$ the bounded measurable tests can be approximated in $L^1(\pi+\mu)$ by continuous tests with the same bound by regularity. This also approximates their exponential integrals. The claim follows.

### Upper bound and compactness.

The dual gives lower semicontinuity. For $h_K=(v-K)_+$ and every $c>0$, $0\le\Psi(ch_K)\le\log\pi(e^{ch_K})\to0$ as $K\to\infty$. Hence $J\le M$ implies $\nu(h_K)\le (M+\Psi(ch_K))/c$, giving uniformly vanishing first moment tails by first choosing $c$ large and using $v\mathbf1_{v>2K}\le2h_K$. Such sets are relatively compact by tightness and truncation, proving goodness.

For every $M>0$ and integer $j\ge1$, choose $c$ with $c/j>M+j+1$. Exponential Markov and the limit defining $\Psi$ give a $K_j$ with

$$
\Pr(\nu_R(h_{K_j})>1/j)\le e^{-(M+j)R}
$$

for all large $R$. Increase $K_j$ for the finitely many earlier indices, possible since every sample has finite support in a bounded interval at each fixed $R$. The intersection of the constraints $\nu(h_{K_j})\le1/j$ is compact by the same tail argument. The probability of its complement is at most $\sum_{j\ge1}e^{-(M+j)R}$. On the intersection with a closed set $E$, for every real $b<\inf_E J$ each point admits a test $g$ with $\nu(g)-\Psi(g)>b$. These strict inequalities give an open cover. Use a finite subcover and exponential Markov for each test. Taking $M>b$ proves the upper bound.

### Lower bound.

Fix a probability $\nu$ of finite rate in an open set. A neighborhood in that set is specified by finitely many tests $g_1,\ldots,g_d$ and a ball about $x=(\nu(g_i))_i$. Write $Y_R=(\nu_R(g_i))_i$ and $\psi(\theta)=\Psi(\sum_i\theta_i g_i)$. For $a>0$ maximize

$$
\theta\cdot x-\psi(\theta)-a|\theta|^2/2 .
$$

The first two terms sum to at most $J(\nu)$, and the value at zero is zero. A maximizer exists and satisfies $y=\nabla\psi(\theta)=x-a\theta$, with $a|\theta|^2\le2J(\nu)$. Thus $y$ is in the ball for sufficiently small fixed $a$.

Tilt the finite law by $e^{R\theta\cdot Y_R}$ with its normalizing constant. Under this law $Y_R$ converges in probability to $y$. Indeed exponential Markov for small positive and negative multiples of each coordinate uses $\psi(\theta+h)-\psi(\theta)=h\cdot y+o(|h|)$. Undoing the tilt on a ball of radius $\delta$ around $y$ inside the given ball gives a lower logarithmic rate of at least $\psi(\theta)-\theta\cdot y-|\theta|\delta$. Let $\delta\downarrow0$. Since $\theta\cdot y-\psi(\theta)\le\theta\cdot x-\psi(\theta)\le J(\nu)$, this proves the lower bound.

In particular every fixed continuous test of at most linear growth concentrates exponentially at its integral under $\pi\otimes\beta$. Indeed a closed deviation set a positive distance away in that test has strictly positive infimum by goodness and uniqueness of the zero. The same conclusion with a moving center $\pi_t\otimes\alpha$ holds uniformly on compact ranges of $t$, where $\pi_t$ uses $s_t$ in place of $s_{t_0}$. Otherwise an offending subsequence would have convergent parameters, contradicting the fixed-limit assertion. This argument gives no Gaussian fluctuation estimate.
