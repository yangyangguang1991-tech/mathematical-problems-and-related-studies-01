# An upper bound for the Carmichael count

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-017](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-017) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

We refine the logarithmic upper estimate for the Carmichael count while retaining the complete implicit saddle parameter. Exponential weights in the number of prime factors give a joint upper bound for deviations of the length and of a modulus selected by a maximal divisor. The concentration statements relative to the actual count require a lower bound of comparable precision.

## Results

All logarithms are natural. Throughout $X$ tends to infinity. Write

$$
L=\log X,\quad \ell=\log L,\quad a=\log\ell,\quad b=\log a,\quad
 P=L/\ell^2,\quad I(v)=\int_0^v\frac{e^u-1}{u}\,du,\quad I(s_0)=\ell .
$$

The solution $s_0>0$ is unique by monotonicity. Put $\mu=I'(s_0)$ and let $\gamma$ be Euler's constant. Two integrations by parts on $[1,v]$ give

$$
I(v)=\frac{e^v}{v}(1+1/v+O(v^{-2})),\quad
 s_0=a+b+(b-1)/a+O(b^2/a^2),\quad
 \ell/\mu=1+1/s_0+O(s_0^{-2}).
$$

For the middle estimate substitute the indicated expression into $s_0-\log s_0+1/s_0+O(s_0^{-2})=a$. The derivative of the explicit left side tends to one.

Let $C(X)$ count Carmichael numbers $N\le X$, let $\omega$ count distinct prime factors, and put

$$
\Delta=2a^2+ab-b^2+2b,\qquad
 T=Ls_0/\ell+P\Delta,\qquad N_0=P\ell/\mu,\qquad
 D_0=16/5,\quad B_0=4+\gamma+\log D_0 .
$$

For each $N$ take a maximal divisor $d$ under divisibility subject to $d\lambda(d)\le X$, breaking ties by least value, where $\lambda$ is Carmichael's function. Let $K=\omega(\lambda(d))$, let $p_K$ be the $K$th prime with $p_0=1$, and set $h_N=\max(1,p_K/P)$.

**Theorem.** Uniformly for real $\beta$ in a fixed compact interval,

$$
\log\sum_{\substack{N\le X\\N\ {\rm Carmichael}}}
 e^{\beta\sqrt\ell(\omega(N)-N_0)}
 \le L-T+P(B_0+\beta^2/2+o(1)).
 \tag{1}
$$

In particular $\limsup_{X\to\infty}(\log C(X)-L+T)/P\le B_0$.
For fixed $r,t\ge0$, the count subject to both

$$
|\omega(N)-N_0|\ge rP/\sqrt\ell,\qquad |h_N-s_0|\ge t\sqrt{s_0}
$$

is at most

$$
\exp\left(L-T+P\left(B_0-\tfrac12(r^2+t^2)+o(1)\right)\right).
 \tag{2}
$$

These are absolute upper bounds. For example, if along some sequence $\log C(X)\ge L-T+(B_0-A+o(1))P$ with $A$ fixed, the indicated fraction tends to zero there whenever $r^2+t^2>2A$. No such lower estimate is assumed in (1) or (2).

### Historical scope.

[Pomerance, p. 590, (13)](https://math.dartmouth.edu/~carlp/PDF/paper32.pdf#page=4) already gives the first three displayed terms in the expansion of $s_0$ at the scale $L/\ell$. See also [Canfield, Erdős and Pomerance, Theorem 5.1](https://math.dartmouth.edu/~carlp/PDF/paper39.pdf#page=19) on the related Rankin method for factorizations. Truncating $s_0$ at those three terms would lose the precision of (1). For the lower-bound problem see [Granville with Claude, Theorems 1.1](https://arxiv.org/pdf/2612.25606v1#page=1)--[1.3](https://arxiv.org/pdf/2612.25606v1#page=2). Their result $C(X)=X^{1-o(1)}$ and the separate conditional conclusions have different precision from (1).

## A stratification by maximal divisors

Let $\lambda$ be the Carmichael function, $\lambda(1)=1$, and let $\omega$ count distinct prime factors. For each Carmichael number $N\le X$, take a divisor $d$ maximal under divisibility subject to $d\lambda(d)\le X$, breaking ties by the smallest numerical value. This is possible since 1 is eligible. Write $H=\lambda(d)$ and $K=\omega(H)$. For $u>0$ let $C_K(X;u)$ be the sum of $u^{\omega(N)}$ over these $N$ with the specified $K$.

**Counting lemma.** In a fixed nonempty class take $0\le\tau=O(a/\ell)$, $\alpha=1-\tau$, $|\log u|=O(\sqrt\ell)$ and define

$$
B_H=\prod_{q\mid H}(1-q^{-\alpha})^{-1},\qquad
 A_H=\sum_{\substack{p>2\\p-1\mid H}}p^{-\alpha}.
$$

Here $p,q$ are prime. Suppose $u B_H\ll L$ uniformly for the moduli in the class. Then

$$
\log C_K(X;u)\le(1-\tau)L-K\log K+
 O((a+|\log u|)K)+\max_H uA_H+o(P).
 \tag{C1}
$$

The maximum may be taken over just the moduli that occur. Use $0\log0=0$. The constants are uniform under fixed constants in the hypotheses. The same proof applies to any subcollection in the class.

### The complementary factor.

Korselt's criterion gives odd squarefree $N$ and $p-1\mid N-1$ for every $p\mid N$. Write $R=X/d$, $m=N/d$. Then $H\le R$ and $dm\equiv1\bmod H$, leaving at most $2R/H$ possibilities. For each $p\mid m$, maximality gives
$R<p\operatorname{lcm}(H,p-1)<Hp^2$.
If $m$ has at least three prime factors, $R\ge m>(R/H)^{3/2}$, so $R<H^3$.

When $R>H^3$ it remains to consider $m=1,p,qp$ with $q<p$. For $1\le v\le X$ and $Z\ge1$,

$$
\#\{j\le Z:j\mid v\}\le Z^{1/3}\prod_{q\mid v}(1-q^{-1/3})^{-1}
 \le Z^{1/3}\exp(O(L^{2/3})).
$$

Indeed $\omega(v)\le L/\log 2$ and bounding the sum of inverse cube roots by that over the first $O(L)$ integers suffices. For $m=p$, $d>1$ by compositeness and $p-1\mid d-1$. For $m=qp$, $q\le\sqrt R$ and $p-1\mid dq-1$ with $1\le dq-1\le X$. Sum the divisor bound using $\sum_{j\le\sqrt R}(R/j)^{1/3}\ll R^{2/3}$. This gives at most $R^{2/3}\exp(O(L^{2/3}))$ complements. Raise this bound to $3\tau$ and the congruence bound to $1-3\tau$, then multiply. For $R\le H^3$ the congruence bound alone suffices. Together,

$$
\#\{m\}\le 2R^{1-\tau}H^{-1+3\tau}\exp(O(\tau L^{2/3})).
$$

For $R>H^3$ the additional weight $u^{\omega(m)}$ is at most $\max(1,u^2)$. For $R\le H^3$ and $\log m\le L^{2/3}$ it is at most $\exp(O(L^{2/3}\sqrt\ell))=\exp(o(P))$. Otherwise the elementary factorial lower bound $m\ge\omega(m)!$ gives $\omega(m)\ll\log m/\ell\le3\log H/\ell$ up to an absolute constant. Thus in all cases we may use

$$
\sum_m u^{\omega(m)}\le R^{1-\tau}H^{-1+3\tau+\nu}\exp(o(P)),
 \qquad \nu=C|\log u|/\ell
 \tag{C2}
$$

for an absolute $C$. Here $\tau L^{2/3}=o(P)$.

### Summing over divisors with a given modulus.

Every full power $q^e\parallel H$ with $q>L^4$ divides $p-1$ for some $p\mid d$, since $d$ is squarefree. Assign each such power to one of its possible primes. Group powers with the same assigned prime into blocks. If $D$ is the product of a block, the weight sum for its assigned prime is at most

$$
\sum_{\substack{D\mid p-1\\p-1\mid H}}u p^{-\alpha}
 \le u D^{-\alpha}\sum_{v\mid H/D}v^{-\alpha}\le u B_H D^{-\alpha}.
$$

For distinct assigned primes the remaining primes have combined subset weight at most $\exp(uA_H)$. After this estimate we can drop distinctness in the upper bound for the assignments. If $j$ powers have been processed, the next power can join at most $j$ blocks or start a new block at cost $u B_H$. Hence, summing over all partitions,

$$
\sum_{\substack{d\ {\rm odd,\ squarefree}\\\lambda(d)=H}}
 u^{\omega(d)}d^{-\alpha}\le e^{uA_H}
 \prod_{\substack{q^e\parallel H\\q>L^4}}(uB_H+K)q^{-e\alpha}.
 \tag{C3}
$$

Each valid $d$ is counted at least once. Requiring one distinct prime per large power at the outset could omit valid divisors.

### Summing the moduli.

Use (C2) and (C3), replace $uB_H+K$ by $C_1 L$ before extending the sum to arbitrary moduli with $K$ distinct prime divisors, and keep $\tau,u$ fixed. Apart from $X^\alpha\exp(\max_H uA_H+o(P))$, the sum is at most $V^K/K!$, where

$$
V=\sum_{q\le L^4}\frac1{q^{1-3\tau-\nu}-1}
 + C_1L\sum_{q>L^4}\frac1{q^{2-4\tau-\nu}-1}.
$$

Indeed ordering the distinct primes introduces $K!$, and unrestricted repetition then gives an upper bound. The first sum is $O(L^{12\tau+4\nu}\sum_{q\le L^4}1/q)$ and the second is $O(L^{-3+16\tau+4\nu})$ by summing over integers. Thus $\log V\le O(a+|\log u|)$. Stirling's inequality gives (C1).

The classical use of divisors and congruences in this problem is visible in [Pomerance, Selfridge and Wagstaff, proof of Theorem 6, p. 1014](https://math.dartmouth.edu/~carlp/PDF/paper25.pdf#page=12). Here the choice of $d$ allows different $\tau$ in different classes, and $K$ concerns $\lambda(d)$, which may have fewer prime factors than $\lambda(N)$.

## A weighted estimate for the smooth factor

Let $w=\log y=\ell+O(a)$, $\alpha=1-v/w$ with $v=s_0+O(\ell^{-1/2})$, and define

$$
B_y(\alpha)=\prod_{q\le y}(1-q^{-\alpha})^{-1},\qquad
 \mathcal B=\prod_{q\le y}\sum_{j=0}^{e_q}q^{-j\alpha},
 \qquad e_q\in\{0,1,\ldots,\infty\}.
$$

Letters $p,q$ denote primes. A permitted $m$ has all prime factors at most $y$ and valuations bounded by $e_q$. Uniformly for $v'=s_0+O(1)$,

$$
\log B_y(1-v'/w)=\log w+\gamma+I(v')+o(1). \tag{S1}
$$

Indeed at $v'=0$ use Mertens' product. Higher prime powers change the logarithm by $O(v'/w)$ by comparison with $\sum_q(\log q)q^{-3/2}$. For first powers integrate $(e^{v'u/w}-1)$ against $\sum_{q\le e^u}1/q=\log u+C+O(u^{-2})$ from $\log2$ to $w$, using the prime number theorem with remainder. The main integral is $I(v')+O(v'/w)$. The error is
$O(v'/w+e^{v'}/w^2+(v'/w)\int_{\log2}^w e^{v'u/w}u^{-2}du)=o(1)$
by splitting at $w/2$ and using $e^{v'}\ll a\ell$.

**Smooth factor lemma.** Suppose $\log(B_y(\alpha)/\mathcal B)=O(a^2)$.
Let $d\ge1$ have no prime divisor at most $y$ and $\log d\le\ell^{7/4}$. For either sign,

$$
\sum_{\substack{m\ {\rm permitted}\\dm\pm1\ {\rm prime}}} m^{-\alpha}
 \le (16/5+o(1))\mathcal B/\ell^2 . \tag{S2}
$$

The errors are uniform for fixed constants in the hypotheses. The same conclusion holds with $(dm\pm1)^{-\alpha}$ on the left and $d^{-\alpha}\mathcal B$ on the right. We give the sieve details since a bound for the unweighted sum of progression errors must suffice.

*Concentration.* Write $\xi=\ell^{-1/8}$. Even without the caps the mass outside

$$
|\log m-w\mu|\le \xi\ell^2 \tag{S3}
$$

is at most $B_y(\alpha)\exp(-c\ell^{3/4})$ for an absolute $c>0$. Apply exponential Markov bounds to the two tails with shifts $\pm c_0\xi/w$ in the exponent. By (S1) the log moment after centering is $O(c_0\xi\sqrt\ell+c_0^2\xi^2\ell)+o(1)$ since $I'(v)=\mu+O(\sqrt\ell)$ and $I''(v+O(\xi))\ll\ell$. The negative term is $-(1+o(1))c_0\xi^2\ell$, which dominates for sufficiently small fixed $c_0$. Within (S3), $\log m\sim\ell^2$ uniformly. Thus only even $m$ can contribute there. If $e_2=0$ the lemma follows already. The change in the weight for the second assertion is asymptotically exact on (S3) and costs a factor at most two off it.

*Local restrictions.* Normalize all $y$-smooth integers by the weights $m^{-\alpha}/B_y(\alpha)$. Prime exponents are independent geometric variables. Among even integers the violated cap at $q$ is divisibility by $c_q=q^{e_q+1}$ for finite $e_q$. Its conditional probability is $c_q^{-\alpha}$ at odd primes and $2^\alpha c_2^{-\alpha}$ at 2. Their sum is $O(a^2)$ since $\sum c_q^{-\alpha}\le\log(B_y/\mathcal B)$. Drop the conditions with $c_q>y^2$ at probability cost $O(y^{1-2\alpha})$. For the others replace their joint avoidance indicator by

$$
V(m)=\sum_{\substack{J\ {\rm subset\ of\ retained\ primes}\\ |J|\le h}}
 (-1)^{|J|}\mathbf1_{\operatorname{lcm}_{q\in J} c_q\mid m},
 \qquad h=2\lceil a^4\rceil .
$$

This weight is nonnegative and majorizes the indicator by the even Bonferroni inequality. For $j$ violations its excess is at most $\binom j{h+1}$, with expectation at most $(O(a^2))^{h+1}/(h+1)!$. Thus the mean absolute discrepancy from the original indicator is $o(e^{-A a^2})$ for every fixed $A$. In the expansion on even $m$ the divisibility requirements are $m=un$ with $u=\operatorname{lcm}(2,\{c_q:q\in J\})$. We have $\log u=O(a^4\ell)$ and $\sum_J u^{-\alpha}\le\exp(O(a^2))$ by independence.

*Progression errors.* Fix small $\epsilon>0$, put $\theta=5/8$, $D=\exp((\theta-2\epsilon)\ell^2)$ and $Z=\sqrt D$. For odd squarefree $f\le D$ define $S_f$ as the sum of $m^{-\alpha}V(m)$ over even $y$-smooth $m$ in (S3) with $f\mid dm\pm1$. Then

$$
S_f=\frac1{\varphi(f)}
 \sum_{\substack{m\ {\rm even},\ P^+(m)\le y,\ (dm,f)=1\\ m\ {\rm in}\ \text{(S3)}}}
 m^{-\alpha}V(m)+E_f,\qquad
 \sum_f |E_f|\ll_\epsilon B_y(\alpha)\exp(-c_\epsilon\ell/a^2).
 \tag{S4}
$$

Here $P^+(1)=1$. In a term $m=un$ with $(du,f)>1$ both contributions vanish. Otherwise use the class $\mp(du)^{-1}\bmod f$ for $n$. At every endpoint $x$ in (S3), $\log(x/u)\sim\ell^2$, $\log(du)=o(\ell^2)$, $D\le(x/u)^{\theta-\epsilon}$ and $(\log(x/u))^C\le y\le(x/u)^{1/C}$ for any fixed large $C$. Thus [Pascadi, Theorem 6.4](https://arxiv.org/pdf/2505.00653v2#page=38) applies with numerator $\mp1$, denominator $du$ and parameter $A=0$. Its error summed over moduli is $\ll\Psi(x/u,y)\exp(-c_\epsilon\ell/a^2)$ since $\log(x/u)/\log y\sim\ell$. Here $\Psi$ counts smooth integers. In partial summation use

$$
x^{-\alpha}\Psi(x/u,y)\le u^{-\alpha}B_y(\alpha),\qquad
 \alpha\int_0^\infty x^{-1-\alpha}\Psi(x/u,y)\,dx=u^{-\alpha} B_y(\alpha).
$$

The sum over $J$ is absorbed by reducing $c_\epsilon$. One may use half-open intervals throughout, with left limits at a closed lower endpoint.

*Selberg weights with restricted support.* Let $\mathcal D$ be the odd squarefree $j\le Z$ with $\omega(j)\le\lceil a^2\rceil$. For real coefficients $\lambda_1=1$, $|\lambda_j|\le1$ supported there, majorize the prime indicator on (S3) by
$(\sum_{j\mid dm\pm1}\lambda_j)^2$, since $dm\pm1>Z$. In the expansion each $f=[j,k]$ occurs at most $3^{\omega(f)}\le3^{2\lceil a^2\rceil}$ times. This factor is absorbed in (S4). In its main term undo the Bonferroni truncation and extend (S3) to all even permitted $m$. The absolute error is $o(\mathcal B/\ell^2)$ by the preceding estimates and $\sum_{f\le D}1/\varphi(f)\ll\log(2D)$, using $f/\varphi(f)=\sum_{j\mid f}\mu_{\rm M}(j)^2/\varphi(j)$ with $\mu_{\rm M}$ the Möbius function.

The even mass $M$ is at most $2^{-\alpha}\mathcal B$ by the truncated geometric law. Conditional on this mass, write $r_q'$ for the probability of $q\mid m$ at each odd prime. Then $0\le r_q'\le q^{-\alpha}$ and it vanishes for $q>y$. Independence gives the main quadratic form

$$
M\sum_{j,k\in\mathcal D}\lambda_j\lambda_k g([j,k]),\qquad
 g(q)=\mathbf1_{q\nmid d}(1-r_q')/(q-1),
$$

with multiplicative extension to squarefree integers. Delete from $\mathcal D$ all multiples of primes with $g(q)=0$, assigning zero coefficients there. This leaves a divisor-closed set $\mathcal D'$. Put $h(q)=g(q)/(1-g(q))$, extended multiplicatively, and $G=\sum_{j\in\mathcal D'}h(j)$. To see the optimal value directly, divide out $M$. The form becomes

$$
\sum_{r\in\mathcal D'} h(r)^{-1}
 \left(\sum_{j\in\mathcal D',\,r\mid j}\lambda_j g(j)\right)^2
$$

by expanding $1/g((j,k))$. Prescribe the inner sums to be $\mu_{\rm M}(r)h(r)/G$. Möbius inversion gives $\lambda_1=1$ and absolute coefficient

$$
\frac{\prod_{q\mid j}(1+h(q))}{G}
 \sum_{\substack{jv\in\mathcal D'\\(j,v)=1}}h(v)\le1
$$

because every product of $v$ with a divisor of $j$ belongs to $\mathcal D'$, without repetitions. The form has value $1/G$.

Finally $G\ge(1/2+o(1))\log Z$. For the reference weights $1/\varphi(j)$ the sum on odd squarefree $j\le Z$ is asymptotic to $\tfrac12\log Z$. Indeed their Dirichlet series divided by $\zeta(1+s)$ has an absolutely convergent product near $s=0$ with value $1/2$, by cancellation of the first-order prime terms, and convolution with $1/n$ gives the claim. The omitted tail $\omega(j)>\lceil a^2\rceil$ costs $O(2^{-a^2}(\log Z)^2)$ by the Euler product with weights $2^{\omega(j)}$. Assign $h(q)=0$ at deleted primes. Replacing the reference factors by $h(q)$ loses at most

$$
O(\log Z)\sum_{q\le Z,\ q>2}
 \left(\frac1{q-1}-h(q)\right)_+
 \ll(\log Z)\left(\sum_{q\mid d}\frac1q+
 \sum_{q\le y}\frac{q^{1-\alpha}-1}{q(q-1)}\right)=o(\log Z).
$$

For this estimate decrease factors only, telescope the product and sum the remaining reference weights. The map $x/(1-x)$ has bounded derivative on $[0,1/2]$. The first sum is $O(\ell^{7/4}/y)$ and the second tends to zero by dominated convergence. Hence $M/G\le(1+o(1))\mathcal B/\log Z$. Let $\epsilon$ tend to zero after $X\to\infty$. This gives (S2) with $2/\theta=16/5$.

## Application to the weighted count

For the class with parameter $K$ write $z=\max(P,p_K)$, $h=z/P$, $w=\log z=\ell-2a+\log h$. As $\vartheta(p_K)\le\log H\le L$, the prime number theorem gives $z\le(1+o(1))L$. Set

$$
u=e^{\beta\sqrt\ell},\quad
 s=s_0-\frac{a+\gamma+\log D_0+\log u+\beta^2/2}{\mu},
 \quad \tau=s/w,\quad \alpha=1-\tau .
$$

Here $s=s_0+O(\ell^{-1/2})$. In (S1) use $y=z$. Since $I''(s_0)\sim\ell$ and $I'''(s_0+O(\ell^{-1/2}))\ll\ell$, Taylor's formula gives

$$
I(s)=\ell-a-\gamma-\log D_0-\log u+o(1),\qquad
 u B_z(\alpha)=(1+o(1))L/D_0.
$$

The quadratic Taylor correction is $\beta^2/2+o(1)$, which explains the shift in $s$. Rearrangement gives $B_H\le B_z(\alpha)$, so (C1) applies. We claim

$$
\max_H uA_H\le(1+o(1))P. \tag{3}
$$

Indeed set $B_{\rm fin}=\sum_{j\mid H} j^{-\alpha}$. If $B_{\rm fin}\le B_z(\alpha)/\ell^3$, the map $p\mapsto p-1$ gives this immediately. Otherwise write $p-1=dm$ with the prime factors of $d$ larger than $z$ and $m$ $z$-smooth. Let $B_>$ be the sum of $d^{-\alpha}$ over such divisors of $H$. Even at exponent $-\alpha+1/(3\ell)$ this sum is $\le\exp(O(a))$, since $\omega(H)\le\pi(z)$ and $\pi(z)z^{-\alpha+1/(3\ell)}\ll a$. Thus $B_{\rm fin}=B_>\mathcal B$ with $e_q=v_q(H)$ in (S2) and $\log(B_z(\alpha)/\mathcal B)=O(a)$. The tail $\log d>\ell^{7/4}$ is negligible by the shifted estimate, with relative cost $\exp(-\ell^{3/4}/3+O(a))$. Applying (S2) for the other $d$ and summing gives $A_H\le(D_0+o(1))B_{\rm fin}/\ell^2$, proving (3).

Subtract $N_0\log u$ in (C1). The identity $N_0=P\ell/\mu$ cancels the term linear in $\log u$ when expanding

$$
\tau L+N_0\log u
 =\frac L\ell s_0+
 P\left(2as_0-s_0\log h-a-1-\gamma-\log D_0-\beta^2/2+o(1)\right).
$$

Indeed $0\le\log h\le2a+o(1)$, so the second-order denominator error after division by $P$ is $O(a^3/\ell)$ and the cross term from $s-s_0$ is $O(a/\sqrt\ell)$. Also $a\ell/\mu=a+1+o(1)$.

For $p_K>P$, $K=z/w+O(z/w^2)$, hence
$K\log K-O((a+|\log u|)K)\ge\eta hP$ with $\eta=1-C_2/\sqrt\ell$ for a sufficiently large fixed $C_2$. Keep $\eta$ inside the optimization because $h$ can grow. Then

$$
\eta h-s_0\log h
 =s_0-s_0\log s_0+s_0\log\eta+\Phi(\eta h),\qquad
 \Phi(v)=v-s_0-s_0\log(v/s_0)\ge0.
$$

We have $s_0\log\eta=o(1)$. If $p_K\le P$, the total cost $K\log K-O((a+|\log u|)K)$ is at least $-o(P)$, since $K=O(P/\ell)$. Here $h=1$ and the excess over the minimum $s_0-s_0\log s_0$ tends to infinity on the normalized scale.

Finally $2as_0=2a^2+2ab+2b-2+o(1)$ and $s_0\log s_0=ab+b^2+b+o(1)$, so
$2as_0+s_0-s_0\log s_0-a=\Delta-2+o(1)$.
There are $O(1+L)$ classes, costing $o(P)$ on taking logarithms. These estimates prove (1). Under $|h-s_0|\ge t\sqrt{s_0}$ the extra saving from $\Phi$ is at least $t^2/2+o(1)$ by monotonicity on either side of the minimum and Taylor expansion at the two endpoints. The displacement from multiplying either endpoint by $\eta$ is $o(\sqrt{s_0})$. Apply (1) restricted to these classes with $\beta=r$ and $-r$ separately. On each corresponding tail the exponential weight is at least $\exp(r^2P)$. Summing gives (2).

### Alternative inputs and checks.

Replacing the distribution theorem in (S4) by [Harper, Theorem 1](https://arxiv.org/pdf/1208.5992v1#page=3) gives the same conclusions with $D_0=4$. Indeed for smoothness $y$ at endpoint $x'$ one has $\Psi(x',y)\ge(x')^{1-o(1)}$ by taking all products of $\lfloor\log x'/\log y\rfloor$ distinct primes at most $y$. Hence level $(x')^{1/2-\epsilon}$ absorbs the extra square-root error. For the unweighted estimate with unspecified $O(P)$ remainder one can also use the multiplicative large sieve.
