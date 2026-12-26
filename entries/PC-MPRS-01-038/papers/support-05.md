# Counting Carmichael numbers with prescribed prime factor classes

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-038](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-038) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

We count Carmichael numbers of each sufficiently large length with every prime factor in one reduced residue class. The same construction allows every prime factor to have a specified Frobenius conjugacy class in a fixed finite Galois extension. We separate the prime estimate, an average over multipliers and the exact-length product argument.

## Two ways to prescribe the prime factors

Let $R$ be the number of distinct prime factors. For fixed $b>0$ consider the bounds

$$
\#\{N\}\ge R^{bR},\qquad
 N\le \exp(CR\log R\log\log R),\qquad
 p\mid N\ \Longrightarrow\ p\le\exp(C\log R\log\log R).
 \tag{1}
$$

The integers $N$ counted in each statement are Carmichael numbers with exactly $R$ prime factors.

**Theorem A.** Fix $m\ge1$ and $(a,m)=1$. Require $p\equiv a\bmod m$ for every prime $p\mid N$. Then (1) holds for all sufficiently large integers $R$ whenever

$$
C>(1+b)\frac{72}{5\log(3/2)}.
$$

In particular $N\equiv a^R\bmod m$. For $b=0.01$ one may take $C=36$. The least such number $S_R$ without the size restrictions satisfies

$$
\limsup_{R\to\infty}\frac{\log S_R}{R\log R\log\log R}\le \frac{72}{5\log(3/2)}
$$

by taking arbitrarily small fixed $b$. For sharper minima using other prime estimates see [PC-MPRS-01-015](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-015). The unrestricted and $3\bmod4$ minima are [A006931](https://oeis.org/A006931) and [A394179](https://oeis.org/A394179).

**Theorem B.** Let $E/\mathbb Q$ be a fixed finite Galois extension and $\mathcal C$ a conjugacy class of its Galois group. Require every prime divisor to be unramified in $E$ with Frobenius class $\mathcal C$. For every $b>0$ there is $C=C(E,\mathcal C,b)$ such that (1) holds for every sufficiently large $R$. Any fixed finite set of primes can be excluded in either theorem.

[Larsen and Wright, Theorem 1](https://math.colgate.edu/~integers/aap15/aap15.pdf#page=1) gives existence for all large $R$ without the prime-factor restrictions. [Banks, Güloğlu and Yeager, Theorem 1.1](https://doi.org/10.4153/CMB-2012-034-x) proves infinitude with a Frobenius class and unrestricted length. We use the construction of primes with a common multiplier from [Alford, Granville and Pomerance](https://math.dartmouth.edu/~carlp/PDF/paper95.pdf#page=3) and the shifted-prime selection method of [Larsen](https://arxiv.org/pdf/2504.09056v2#page=17). The notes accompanying this paper give the selection and character arguments in full. No assertion of infinitely many examples at a fixed length is made.

## A prime estimate in the Frobenius case

We first prove the input needed in Theorem B. Let $L_0$ be a product of distinct odd primes tending to infinity with all its prime factors tending to infinity. After deleting at most one prime factor to obtain $L$, there is a fixed $A_E$ such that for every unit class $v\bmod L$ and every $x\ge L_0^{A_E}$,

$$
\#\{p\le x:p\equiv v\bmod L,\ {\rm Frob}_p(E)=\mathcal C\}
 \gg_E\frac{x}{\varphi(L)\log x}. \tag{2}
$$

Here the notation for Frobenius means the conjugacy class at an unramified prime. We need the same deleted prime for all $v$ and all $x$ in this range.

Choose $g\in\mathcal C$ and put $K=E^{\langle g\rangle}$. For $d\mid L_0$ let $E_d=E(\zeta_d)$. For large parameters $E$ and $\mathbb Q(\zeta_d)$ have coprime discriminants and intersection $\mathbb Q$, since their intersection is unramified at every finite prime. The Galois group over $\mathbb Q$ is the direct product. Its abelian subgroup over the fixed field $K$ is

$$
H_d=\langle g\rangle\times(\mathbb Z/d\mathbb Z)^\times .
$$

It meets every class $\mathcal C\times\{v\}$. Define

$$
W_d=|D_K|[K:\mathbb Q]^{[K:\mathbb Q]}
       \max_{\chi\in\widehat H_d}N_{K/\mathbb Q}\mathfrak f_\chi ,
$$

where $\mathfrak f_\chi$ is the finite Hecke conductor and $D_K$ the discriminant. Then $W_d\ll_E d^{[K:\mathbb Q]}$. Indeed the first component ranges over finitely many fixed characters. The cyclotomic component is pulled back by the ideal norm, with finite conductor dividing $d\mathcal O_K$ by the ray class definition. Product conductors divide the product of conductors. Also $W_d\le W_{L_0}$ by inflation, and $W_{L_0}\to\infty$ since nontrivial cyclotomic characters at primes $q\mid L_0$ are ramified above $q$ by total ramification and the unramified base change.

Use [Thorner and Zaman, Theorem 1.4 and the paragraph before it](https://msp.org/ant/2019/13-5/ant-v13-n5-p02-p.pdf#page=6). At $d=L_0$ at most one real character has a real zero $1-\beta<1/(8\log W_{L_0})$ near one, with $0<\beta<1$. Such a character must involve a cyclotomic component for large $L_0$, since the finitely many fixed Hecke functions have no zeros sufficiently close to one. Delete a prime $q$ at which that component is nontrivial. If there is no such zero, delete nothing. The remaining characters inflate to characters of $H_{L_0}$ with identical primitive Hecke functions. Thus a possible exceptional zero at the new scale $W_L$ must satisfy

$$
1-\beta\ge 1/(8\log W_{L_0}).
$$

The scale in this bound is deliberately kept at the original modulus.

The cited theorem gives a main factor $|\mathcal C|/([E:\mathbb Q]\varphi(L))$ times $\operatorname{Li}(x)$, possibly corrected inside that factor by $\pm\operatorname{Li}(x^\beta)$. Its relative error with respect to the corrected term is

$$
O\left(\exp(-c\log x/\log W_L)+\exp(-c_E\sqrt{\log x})\right)
$$

for $x\ge W_L^{c_2}$ with absolute positive $c,c_2$. If $L=1$ one can use ordinary fixed-field Chebotarev. Otherwise choose $A_E$ sufficiently large. The error is at most $1/4$, and $\operatorname{Li}(x^\beta)/\operatorname{Li}(x)\le1/2$ whenever the exceptional term occurs, by the lower bound for $(1-\beta)\log x$. This proves (2). The residue restriction in (2) is used at every unit class. The estimate of [Banks, Güloğlu and Yeager, Theorem 4.1](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/3578BAD37249E537446DC9BF9A736205/S0008439500006743a.pdf/carmichael_meets_chebotarev.pdf#page=5) concerns the class one.

## Choosing the moduli

Write $c_0=\log(3/2)$. Take $0<B<5/12$ and $0.164<\tau<\alpha<1/6$, and choose $A$ with

$$
(1+b)/c_0<A<CB\tau .
$$

For Theorem A this is possible by taking $B\tau$ arbitrarily close to $5/72$. For Theorem B set $m=1$ and first choose $B$ sufficiently small that $1/B-1>A_E$ in (2), then take $C$ sufficiently large. Put $y=(A\log R)^{1/\tau}$ and use [PC-MPRS-01-042](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-042) with $j=1$, $\theta=0.140$, $\rho=0.030$, $\sigma=0.034$, obtaining $Q_0$ with $s_0=\lfloor y^\tau\rfloor$ primes. Define

$$
L_0=\prod Q_0,\qquad w_0=s_0-\lfloor s_0/3\rfloor,\qquad
 U=(m y^{s_0}4^{s_0})^{1/B},\qquad K_0=U/y^{w_0}.
$$

For Theorem A take the exception list in [Alford, Granville and Pomerance, (0.3)](https://math.dartmouth.edu/~carlp/PDF/paper95.pdf#page=3) at $U$. It has $O_B(1)$ members above $\log U$ by their Section 2. For every member dividing $mL_0$ remove a prime of $Q_0$ dividing it. This is possible since $(m,L_0)=1$ and $m<\log U$. For Theorem B use the deletion in (2). With $Q$ remaining, set

$$
s=|Q|,\quad h=\lfloor s/3\rfloor,\quad w=s-h,\quad L=\prod Q,\quad
 D=\{d\mid L:\omega(d)=w\},\quad M=\binom sh2^{-h}.
$$

Keep $U,K_0$ unchanged.

For every $d\in D$ take $Z=dK_0\le U$. We need at least $\gg Z/(\varphi(mL)\log U)$ primes through $Z$ per reduced class modulo $mL$, with the specified Frobenius condition in Theorem B. In Theorem A, $mL\le U^B$ and

$$
Z/U^{1-B}=m y^{s_0}4^{s_0}d/y^{w_0}
 \ge m y^{s_0}4^{s_0}2^{-w}y^{-(w_0-w)}\ge mL ,
$$

since $w_0-w=O_B(1)$. This gives the assertion by (0.3). In Theorem B use $Z\ge K_0\ge L_0^{A_E}$ and (2). In both cases

$$
\log(K_0/(mLq))\ge (1/B-1-2/3+o(1))s_0\log y\gg_B\log U
 \quad(q\in Q).
$$

## A common multiplier and simultaneous character control

Require $p\equiv a\bmod m$ in Theorem A. Impose $p\equiv1\bmod q$ at $q\mid d$, and require $p$ to be a nonzero square different from one at the other $q\in Q$. By the Chinese remainder theorem the number of reduced classes modulo $mL$ is $A_d=\prod_{q\in Q,\ q\nmid d}(q-3)/2$, with

$$
d A_d/\varphi(mL)=(1+o(1))2^{-h}/\varphi(m)
$$

uniformly since $s/y=o(1)$. Write $p=1+dk$ so $1\le k<K_0$. At $q\nmid d$ in $Q$ the condition already excludes $q\mid k$. At $q\mid d$ this divisibility selects one lift modulo $mLq$ of each class, since $d$ is squarefree. By Brun–Titchmarsh, summing over $q\mid d$ the loss per original class is

$$
\ll_B \frac{Z}{\varphi(mL)\log U}\sum_{q\mid d}\frac1q
 =o\left(\frac{Z}{\varphi(mL)\log U}\right).
$$

Let $r(k)$ count the resulting primes for fixed $k$. Different $d$ give different primes. Thus over $1\le k<K_0$, $(k,L)=1$, we have $\sum_k r(k)\gg K_0 M/\log U$. All these primes exceed $(y/2)^w$, allowing any fixed finite exclusions.

Put $F=(\mathbb Z/L\mathbb Z)^\times$ and $G=F^2$. For each odd prime $\ell\mid |G|$ use the common error $e_{J_\ell}$ of [PC-MPRS-01-021](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-021) with $J_\ell=\{q\in Q:\ell\mid q-1\}$. Since every unit class occurs at most $K_0/L+1$ times and there are $O(y^\theta)$ such primes $\ell$,

$$
K_0^{-1}\sum_k\sum_\ell e_{J_\ell}(k)
 \ll (1+L/K_0)y^\theta M\sqrt{s/y}=o(M/\log U),
$$

using $\theta+3\tau/2<1/2$. Maximize $r(k)-4\sum_\ell e_{J_\ell}(k)$. Its maximum is $\gg M/\log U$ by averaging over at most $K_0$ choices. Thus the same $k$ has $r=r(k)\gg M/\log U$ and total error below $r/4$. Since every $\ell>y^\alpha$ and $\log U\ll y^\tau\log y$, also $M/\ell=o(r)$. No nonidentity value of a character of prime order on $G$ has multiplicity as high as $r/2$.

## Counting at both parities

The exponent $\lambda$ of $G$ is the least common multiple of the odd squarefree integers $(q-1)/2$. Thus $\log\lambda=O(y^\theta\log y)=o(\log R)$ and $\log|G|\le s\log y=R^{o(1)}$. Stirling's formula gives

$$
\log M=s\log(3/2)+O(\log s),\qquad
 (Ac_0-o(1))\log R\le\log r\le s\log2.
$$

In particular $R=o(r)$. By the group lemma of [PC-MPRS-01-030](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-030), at least $r'\ge r/2$ terms can be retained with at least $(1-o(1))\binom{r'}R/|G|$ products of length $R$ equal to one modulo $L$. Indeed the relative error tends to zero since $\lambda=R^{o(1)}$. Odd order makes one an admissible target for every length. Each product is also one modulo $k$, and $(k,L)=1$. Thus each predecessor $dk$ divides $kL\mid N-1$. These products are squarefree, composite and distinct by unique factorization. Korselt's criterion applies.

The logarithm of the count is at least $(Ac_0-1-o(1))R\log R$ since $\binom{r'}R\ge(r'/R)^R$. Finally

$$
\log U=(A/(B\tau)+o(1))\log R\log\log R.
$$

The strict inequalities for $A$ prove all the bounds in (1).
