# Weighted primes and finite Euler products

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-017](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-017) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

We bound the sum of $p^{-\alpha}$ when $p-1$ or $p+1$ divides a given integer. The leading upper constant $16/5$ comes from a distribution exponent of $5/8$. The estimate retains the finite Euler factors whenever their product is sufficiently large. A restricted Selberg weight allows the use of an unweighted mean error over the moduli.

## Statement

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

Let $P\le z\le2L$, $t=\log z$, $s=s_0-(a+c)/\ell$, $\alpha=1-s/t$, where $c$ ranges over a fixed compact interval. For any $H\ge1$ with $\omega(H)\le\pi(z)$ put

$$
B=B_z(\alpha)=\prod_{q\le z}(1-q^{-\alpha})^{-1},\qquad
 B_H^{\rm fin}=\sum_{j\mid H}j^{-\alpha},\qquad
 A^\pm(H)=\sum_{\substack{p\ {\rm prime}\\p\pm1\mid H}}p^{-\alpha}.
$$

**Theorem.** Uniformly in $H$ and for either sign separately,

$$
A^\pm(H)\le (16/5+o(1))B/\ell^2,\qquad
 \log B=\ell+\gamma+1-c+o(1).
$$

If $B_H^{\rm fin}\ge B\exp(-C a^2)$ for a fixed $C$, the first inequality also holds with $B_H^{\rm fin}$ replacing $B$ on the right. In fact the latter bound can be multiplied by
$2\sum_{2\mid j,\,j\mid H}j^{-\alpha}/B_H^{\rm fin}$ if the single term $p=2$ is counted separately.

## A weighted estimate for the smooth factor

Let $w=\log y=\ell+O(a)$, $\alpha=1-v/w$ with $v=s_0+O(a^2/\ell)$, and define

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

is at most $B_y(\alpha)\exp(-c\ell^{3/4})$ for an absolute $c>0$. Apply exponential Markov bounds to the two tails with shifts $\pm c_0\xi/w$ in the exponent. By (S1) the log moment after centering is $O(c_0\xi a^2+c_0^2\xi^2\ell)+o(1)$ since $I'(v)=\mu+O(a^2)$ and $I''(v+O(\xi))\ll\ell$. The negative term is $-(1+o(1))c_0\xi^2\ell$, which dominates for sufficiently small fixed $c_0$. Within (S3), $\log m\sim\ell^2$ uniformly. Thus only even $m$ can contribute there. If $e_2=0$ the lemma follows already. The change in the weight for the second assertion is asymptotically exact on (S3) and costs a factor at most two off it.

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

## Passage to either neighbor of a prime

Taylor expansion gives
$I(s)=\ell-(a+c)\mu/\ell+O(a^2/\ell)=\ell-a+1-c+o(1)$.
Equation (S1) proves the stated asymptotic for $B$. By rearranging the primes,
$B_H^{\rm fin}\le\prod_{q\mid H}(1-q^{-\alpha})^{-1}\le B$.
If $B_H^{\rm fin}<B/\ell^3$, the injective map $p\mapsto p\pm1$ and $p^{-\alpha}\le2(p\pm1)^{-\alpha}$ give the first bound. We may therefore work under the stated finite-product hypothesis, increasing $C$ if necessary.

Write $p\pm1=dm$, where the primes of $d$ exceed $z$ and those of $m$ do not. Let $B_>$ be the sum of $d^{-\alpha}$ over the permitted divisors of $H$ of this type. With $y=z$ and $e_q=v_q(H)$ we have $B_H^{\rm fin}=B_>\mathcal B$. For $\eta=1/(3\ell)$,

$$
\log B_>\le\log\prod_{\substack{q\mid H\\q>z}}(1-q^{-\alpha+\eta})^{-1}
 \ll \pi(z)z^{-\alpha+\eta}\ll a.
$$

Consequently $\log(B/\mathcal B)=O(a^2)$, and the part with $\log d>\ell^{7/4}$ costs at most
$2\mathcal B\exp(-\ell^{3/4}/3+O(a))$. For the rest apply (S2) in its second form and sum $d^{-\alpha}$. This proves both bounds. At odd primes $p$ use the actual even mass $M$ in the proof, gaining the stated factor since a positive even proportion is bounded away from zero when $2\mid H$. For odd $H$ the only possible prime is 2.

## Dependence and verification

The main calculation needs the refined progression estimate in [A. Pascadi, On the exponents of distribution of primes and smooth numbers, Theorem 6.4](https://arxiv.org/pdf/2505.00653v2#page=38). Its rational residue is allowed to have a numerator and denominator of product $(x/u)^{o(1)}$. No claim about the distribution of primes in smooth shifted sequences is used.

Using [A. J. Harper, Theorem 1](https://arxiv.org/pdf/1208.5992v1#page=3) in (S4) gives the constant 4 with $\theta=1/2$. Indeed $\Psi(x/u,y)\ge(x/u)^{1-o(1)}$ since products of $k=\lfloor\log(x/u)/\log y\rfloor$ distinct primes at most $y$ give $\binom{\pi(y)}{k}$ choices and $k\asymp\ell$. Thus the extra term involving the level times $\sqrt\Psi$ and a power of the logarithm is negligible. A separate argument uses the multiplicative large sieve. Both signs use a single reduced residue whenever $(du,f)=1$.
