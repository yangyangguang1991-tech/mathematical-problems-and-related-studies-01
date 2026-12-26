# A lower bound from one weighted prime sum

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-017](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-017) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

We transfer one weighted lower bound for primes with smooth predecessors to a lower bound for the Carmichael count. The transfer also works for arbitrary sets of allowed prime factors of bounded cardinality. We retain the loss in the prime supply through the constant term and give a sufficient condition in terms of cumulative counts.

## Scales and conclusion

Write $C(X)$ for the number of Carmichael numbers at most $X$.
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

Define

$$
I(s_*)=\ell-a,\qquad \mu_*=I'(s_*),\quad
 T=Ls_0/\ell+P(2a^2+ab-b^2+2b),\quad
 R=\frac{\log C(X)-L+T}{P}.
$$

For $1\le h\le a^2$, put $z=hP$, $t=\log z$ and $\Phi(h)=h-s_0-s_0\log(h/s_0)\ge0$. Uniformly,

$$
\frac{(s_*/t)L+z-T}{P}=-3+\Phi(h)+o(1),\qquad
 \frac{\ell^2}{\mu_*t}=1+\frac1a+O((1+b)/a^2). \tag{E}
$$

Indeed $s_*-s_0=O(a/\ell)$ by the mean value theorem using $I'(s_0-1)\asymp\ell$. Taylor expansion gives $\ell(s_*-s_0)=-a\ell/\mu+o(1)=-a-1+o(1)$. Use $t=\ell-2a+\log h$ and

$$
2as_0+s_0-s_0\log s_0
 =2a^2+ab-b^2+2b+a-2+o(1)
$$

to get the first identity. For the second, $\mu_*=\mu+O(a)$ and $s_0=a+b+o(1)$. In particular $\Phi(a)=O(b^2/a)=o(1)$.

Let $y=aP$, $t_y=\log y$, $P^+(n)$ be the largest prime factor with $P^+(1)=1$, and let $W=[\mu_*-a\sqrt\ell,\mu_*+a\sqrt\ell]$. The following is the unproved prime hypothesis, for some real $\nu=\nu(X)$ with $|\nu|=O(a)$.

$$
\sum_{\substack{P^+(p-1)\le y\\ \log p/t_y\in W}}
 (\log p)p^{-1+s_*/t_y}\ge L e^\nu. \tag{H}
$$

**Theorem.** Under (H) and the zero-free input (Z) of [PC-MPRS-01-023](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-023),

$$
R\ge4+(1+1/a)\nu+o(1).
$$

The statement applies along any unbounded sequence on which the assumptions hold. For $\nu=\gamma+o(1)$ the resulting lower constant is $4+\gamma$. The upper constant in [PC-MPRS-01-036](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-036) is $4+\gamma+\log(16/5)$. These estimates leave a gap of $\log(16/5)$. If $\nu=-o(a)$, the two inequalities imply $R=o(a)$.

## A weighted construction with variable support

Let $1\le h\le a^2$, $z=hP$, $t=\log z$, and let $S$ be a set of at most $\pi(z)$ primes. Use

$$
\tau_*=s_*/t,\quad \alpha_*=1-\tau_*,\quad
 W=[\mu_*-a\sqrt\ell,\mu_*+a\sqrt\ell],\quad
 m_t=\mu_*t/\ell^2.
$$

Write $p\sim S$ if every prime dividing $p-1$ belongs to $S$. Define

$$
J(h,S)=\frac1L\sum_{\substack{p\sim S\\\log p/t\in W}}(\log p)p^{-\alpha_*}.
$$

The summation variable $p$ is always prime. In this window $\log p=\ell^2(m_t+O(a/\sqrt\ell))$ and $m_t\to1$ uniformly.

**Construction lemma.** Suppose $J(h,S)\ge e^\nu$ where $|\nu|\le D a$ with fixed $D$. Assume (Z) as specified in [PC-MPRS-01-023](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-023). Then

$$
\log C(X)\ge L-\tau_* L-z+
 P(1+\nu/m_t+o(1)). \tag{L}
$$

The errors are uniform in the indicated range. The proof of the completion result is included locally.

### Truncation.

By rearrangement and the Euler product estimate (S1) in [PC-MPRS-01-050](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-050),

$$
\prod_{q\in S}(1-q^{-\alpha_*})^{-1}
 \le B_z(\alpha_*)=\exp(\log t+\gamma+I(s_*)+o(1))=(e^\gamma+o(1))L.
$$

Here and below $q$ denotes a prime. Fix $B>D+5$. Delete primes $q>z\ell^B$ from $S$. For each remaining $q>\sqrt z$ allow exponent one. For $q\le\sqrt z$ allow exponents through $\lfloor 2\ell^2/\log q\rfloor$. Let $H$ be the product of these maximal powers. By the prime number theorem,

$$
\log H\le\pi(z)(\log z+Ba)+2\ell^2\sqrt z
 \le z+O(a^3P/\ell)+o(P)=z+o(P).
$$

Small powers cost no terms since $\log p<2\ell^2$. For each forbidden power $q^j$ the weight of its multiples is bounded by $q^{-j\alpha_*}B_z(\alpha_*)$ using $p-1$ in place of $p$. After division by $L$ the total lost in $J$ is at most

$$
O(\ell^2)\left(\pi(z)(z\ell^B)^{-\alpha_*}
              +\sum_{n>\sqrt z}n^{-2\alpha_*}\right)
 \ll\ell^2(a\ell^{-B}+z^{-1/2+o(1)})=o(e^\nu).
$$

Thus we may require $p-1\mid H$.

### Reserve.

Partition the window for $\log p$ into $O(\ell^2)$ intervals of length at most one. Some interval in $(\log Y-1,\log Y]$ has unnormalized weight at least $L\ell^{-O(1)}$. Each term is at most $Y^{-1}\exp(O(a\ell))$, so the number $n$ of primes there is at least $Y\exp(-O(a\ell))$. Reserve the $\lfloor n/\ell\rfloor$ lightest terms, losing at most a fraction $1/\ell$ of the weight. The reserve still has size at least $Y\exp(-O(a\ell))$.

Apply the completion theorem in [PC-MPRS-01-023](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-023) with $y=a^2P$ and the smallest permitted length. It gives a multiple $M$ of $H$, with $\log M\le\log H+o(P)$, and a budget $U=O(a^2P)=o(L)$. Every unit modulo $M$ is represented by at least $\exp(U-\log H-o(P))$ squarefree products of logarithm at most $U$, using the reserve and auxiliary primes above the window. Each prime used has predecessor dividing $M$. Remove primes dividing $M$ from the unreserved set. There are $O(a^2P)$ of them and each has weight at most $\exp(-(1+o(1))\ell^2)$. The remaining set $\mathcal B$ has total weight at least $(1-o(1))Le^\nu$.

### Counting products.

Put $\beta_0=\alpha_*+(\nu/m_t-\epsilon)/\ell^2$, for $\epsilon>0$ tending to zero sufficiently slowly. Uniformly in the window,

$$
(\alpha_*-\beta_0)\log p=-\nu+\epsilon m_t+O_D(a^2/\sqrt\ell).
$$

Choose $\epsilon$ to dominate the error and the preceding relative losses. Then $\sum_{p\in\mathcal B}(\log p)/(1+p^{\beta_0})\ge L$. At exponent one this sum is $O(\ell^4)$ even by summing over integers. By continuity take $\beta\in[\beta_0,1]$ so that it equals $L-U-L^{2/3}$. Select primes independently with probability $1/(1+p^\beta)$. If $G$ is their product, the mean of $\log G$ is the prescribed sum and its variance is at most $2\ell^2L=o(L^{4/3})$. With probability $1-o(1)$ we have

$$
L-U-2L^{2/3}\le\log G\le L-U.
$$

Each selection has probability $G^{-\beta}/Z$, where

$$
\log Z=\sum_{p\in\mathcal B}\log(1+p^{-\beta})
 =(1+o(1))\sum_{p\in\mathcal B}\frac1{1+p^\beta}=(1+o(1))P
$$

by the uniform size of $\log p$. Hence the logarithm of the number of distinct main products in this interval is at least $\beta_0 L-U+P+o(P)$. Complete each to $1\bmod M$ by representing its inverse. The two sets of primes are disjoint, so unique factorization prevents double counting. Each resulting integer is squarefree, at most $X$ and composite, since $\log G\sim L$ and each prime of $G$ has logarithm at most $2\ell^2$. Korselt's criterion applies. Adding $U-\log H-o(P)$ proves (L).

### Deduction of the theorem.

Take $h=a$, $S$ all primes up to $y$, and use (E) and (L). In general the bound reads $R\ge 4+\nu/m_t-\Phi(h)+o(1)$. Replacing $a$ by $da$ for constant $d>0$ costs $(d-1-\log d)a+o(a)$ for the same supply. The optimal real value $h=s_0$ in this penalty improves on $h=a$ by only $o(1)$.

## Tests for the prime hypothesis

### Tail estimate.

At $\tau=\tau_*+c/\ell^2$ with $|c|\ll a$, the sum of $p^{-1+\tau}$ outside $W$ for $p\sim S$ is $O_A(L\ell^{-A})$ for every fixed $A$. This is also true with the factor $\log p$. Indeed set $\theta=\delta a/\sqrt\ell$ for a sufficiently small constant $\delta>0$. For $u=\log p/t$ above $u_+=\mu_*+a\sqrt\ell$, multiply by $\exp(\theta(u-u_+))$. The resulting sum without the logarithm is at most

$$
e^{-\theta u_+} B_z(1-\tau-\theta/t)
 \le L\exp(-\delta a^2+O(\delta^2a^2+a)).
$$

We used $p^{-1+\tau+\theta/t}\le(p-1)^{-1+\tau+\theta/t}$, rearrangement, (S1) and $I''(s_*+o(1))=O(\ell)$. For a logarithmic weight use that $u e^{-\theta u}$ decreases for $u\ge u_+$. This costs $O(\ell^2)$. Below $u_-=\mu_*-a\sqrt\ell$ reverse the sign of $\theta$ and use $u e^{\theta u}\le u_- e^{\theta u_-}$. The same estimates follow. The argument covers every subset of the indicated primes.

In particular (H) may equivalently be imposed without the window up to $o(1)$ in $\nu$. Also, for $H_0=\operatorname{lcm}(1,\ldots,\lfloor y\rfloor)$, the condition

$$
\sum_{p-1\mid H_0}p^{-1+s_*/t_y}
 \ge (e^\gamma+o(1))\frac{\exp I(s_*)}{\mu_*}
$$

suffices for $\nu=\gamma+o(1)$, by discarding the tails and multiplying by $(1+o(1))\mu_*t_y$. The same reasoning permits a multiplicative loss $\exp(-o(a))$, adding $-o(a)$ in the exponent of (H).

### Dickman comparison.

Let $\rho$ vanish on the negative line, equal one on $[0,1]$ and satisfy $u\rho'(u)=-\rho(u-1)$ for $u>1$. Then $u\rho(u)=\int_{u-1}^u\rho(v)\,dv$ for $u>0$ by differentiation and continuity. This identity gives positivity by a first-zero argument, and monotonicity on the positive axis follows from the equation. Iteration gives $\rho(u)\le1/\lfloor u\rfloor!$. Consequently for every real $s$,

$$
F(s)=\int_0^\infty e^{su}\rho(u)\,du=\exp(\gamma+I(s)).
$$

Indeed changing the order of integration gives $F'=I'F$. For $v\to\infty$, $F(-v)\sim1/v$ and $I(-v)=-\log v-\gamma+o(1)$ by integration by parts and $\Gamma'(1)=-\gamma$. This determines the constant. The probability density $e^{s_*u}\rho(u)/F(s_*)$ has mean $\mu_*$ and variance $I''(s_*)\sim\ell$, so the central half of $W$ has mass $1-o(1)$ by Chebyshev's inequality.

Let $\Pi(x,y)$ count primes $p\le x$ with $P^+(p-1)\le y$. A sufficient hypothesis is

$$
\Pi(y^u,y)\ge B\,\rho(u)\frac{y^u}{ut_y}
 \quad (|u-\mu_*|\le a\sqrt\ell/2),
 \qquad |\log B|=O(a)
$$

with $B>0$ independent of $u$. It gives (H) with $\nu=\gamma+\log B+o(1)$. To see this, write $[v_1,v_2]$ for the central half of $t_yW$ and $v_0$ for the left endpoint of $t_y W$. Set $g(v)=v e^{-\alpha v}$, $\alpha=1-s_*/t_y$. In the central half $g$ decreases. Integrate each prime's contribution to obtain

$$
\int_{v_1}^{v_2}\Pi(e^v,y)(-g'(v))\,dv
 \le \text{left side of (H)}+e^{v_0}g(v_1).
$$

The extra term tends to zero since $v_1-v_0\asymp a\ell^{3/2}$ whereas $(1-\alpha)v_1=O(a\ell)$. The integral is at least

$$
B t_y\int_{v_1/t_y}^{v_2/t_y} e^{s_*u}\rho(u)
 \left(\alpha-\frac1{t_yu}\right)du
 =(1+o(1))B e^\gamma L.
$$

This uses just a cumulative lower bound, with no subtraction of two lower estimates.

### What remains open in this argument.

The needed ratio is $u\sim\log y$. The [Poisson–Dirichlet law for prime predecessors](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-Poisson-Dirichlet-Law-for-Prime-Predecessors-September-24-2026) gives a fixed-ratio result. [Granville with Claude, Theorem 1.3](https://arxiv.org/pdf/2612.25606v1#page=2) assumes $u=A\log y/\log\log y$ for each fixed $A$. Moreover a loss $y^{-o(1)}$ could have logarithm much larger in magnitude than $a$. Neither input gives (H). The method of exceptional characters and auxiliary primes comes from the proof of their Proposition 1.4. The local completion lemma and the tilted product count track the losses at scale $P$.
