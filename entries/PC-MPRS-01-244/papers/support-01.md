# Exact Kolmogorov distance for weighted Poisson sums

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-244](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-244) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

## 1. The atom at zero

Let $F_\theta$ be the generalized Dickman distribution function in [the main paper](manuscript.pdf). Put $H_0=0$, $H_m=\sum_{j=1}^m1/j$ and $c=e^{-\gamma}$. For integers $1\le\ell\le n$ and real $0<\theta\le1$, take independent Poisson variables $P_j$ of means $\theta/j$. Write

$$
Y_\ell=\sum_{j=\ell}^n jP_j,\qquad
 h_\ell=\Pr(Y_\ell=0)=\exp(\theta(H_{\ell-1}-H_n)).
$$

**Theorem.** For every such choice of parameters,

$$
\boxed{\ \sup_{x\in\mathbb R}|\Pr(Y_\ell/n\le x)-F_\theta(x)|=h_\ell\ }.
$$

Equality holds at $x=0$. Thus the result also holds for parameters that vary with $n$. For fixed $\theta,\ell$ the distance is asymptotic to $n^{-\theta}\exp(\theta(H_{\ell-1}-\gamma))$.

Write $F=F_\theta$ and let $f$ denote its density. We use the identities

$$
f(x)=c^\theta x^{\theta-1}/\Gamma(\theta)\quad(0<x\le1),\qquad
 xf(x)=\theta\int_{x-1}^x f(u)\,du\quad(x>0),
$$

where $f$ vanishes on the negative half-line. Section 6 gives a derivation. The relation $xf'(x)=(\theta-1)f(x)-\theta f(x-1)$ for $x>1$ shows that $f(x)$ and $f(x)/x^{\theta-1}$ are nonincreasing on the positive half-line. Moreover $f$ is convex on $[1,\infty)$ since $-f'(x)=((1-\theta)f(x)+\theta f(x-1))/x$ is nonincreasing there for $x>1$.
 
## 2. A gamma quotient estimate

Put $r=1-\theta$. For every integer $k\ge1$,

$$
\int_k^{k+1}t^{-r}\,dt-\frac{\Gamma(k+1-r)}{\Gamma(k+1)}
 \le \frac{r}{12k^{2+r}} .\tag{1}
$$

Let $A_k(s)=\log\int_k^{k+1}t^{-s}\,dt$ and $B_k(s)=\log\Gamma(k+1-s)-\log\Gamma(k+1)$ for $0\le s\le r$. The second derivative of $A_k$ is the variance of $\log t$ under a density proportional to $t^{-s}$. Measuring the squared deviation from the midpoint of the range gives an upper bound $\log^2(1+1/k)/4\le1/(4k^2)$. On the other hand, [DLMF 5.15.1](https://dlmf.nist.gov/5.15#E1) and integral comparison give

$$
B_k''(s)=\sum_{j\ge0}(k+1-s+j)^{-2}\ge1/(k+1)\ge 1/(4k^2).
$$

Thus $A_k-B_k$ is concave and vanishes at $s=0$. By [DLMF 5.4.14](https://dlmf.nist.gov/5.4#E14), its derivative there is

$$
D_k=H_k-\gamma-\int_k^{k+1}\log t\,dt
$$

which tends to zero as $k$ tends to infinity. With $a=k+1$ we have

$$
\begin{aligned}
 D_k-D_{k+1}
 &=\int_{-1}^1(1-|v|)\left(\frac1{a+v}-\frac1a\right)\,dv\\
 &=\int_{-1}^1(1-|v|)\frac{v^2}{a^2(a+v)}\,dv\\
 &\le \frac1{6k(k+1)^2}
 \le\frac1{12k^2}-\frac1{12(k+1)^2}.
 \end{aligned}
$$

The first equality uses the representation $\int_0^1\int_0^1(k+s+t)^{-1}\,ds\,dt$ for the difference of adjacent logarithmic integrals. The linear term cancels by symmetry in the second equality. Summation and concavity now give $A_k(r)-B_k(r)\le rD_k\le r/(12k^2)$. Apply $1-e^{-u}\le u$ and $e^{A_k(r)}\le k^{-r}$ to obtain (1).

## 3. Propagation of the initial errors

First take $\ell=1$ and write $h=h_1$. Define

$$
p_m=\Pr(Y_1=m)/h,\quad g(t)=e^{\gamma\theta}n^{\theta-1} f(t/n),\quad
 a=h e^{\gamma\theta}n^\theta.
$$

Then $g(t)=t^{-r}/\Gamma(\theta)$ on $0<t\le n$, and this power function bounds $g$ from above thereafter. Also $h\int_0^m g(t)\,dt=aF(m/n)$. The generating function

$$
\sum_{m\ge0}p_m z^m=\exp\left(\theta\sum_{j=1}^n z^j/j\right)
$$

agrees with $(1-z)^{-\theta}$ through degree $n$. Comparing coefficients and differentiating the generating function give $p_0=1$ and

$$
p_k=\frac{\Gamma(k+\theta)}{\Gamma(\theta)\Gamma(k+1)}\quad(1\le k\le n),
 \qquad m p_m=\theta\sum_{k=m-n}^{m-1}p_k\quad(m>n).
$$

We need only the positive parts of the following deficits, where $z_+=\max(z,0)$.

$$
d_k=\begin{cases}
 (\int_k^{k+1}g(t)\,dt-p_k)_+,&1\le k\le n,\\
 (g(k)-p_k)_+,&k>n.
 \end{cases}
$$

Equation (1) gives $D_0=\sum_{k=1}^n d_k\le r\pi^2/(72\Gamma(\theta))$, including the cell starting at $n$ by the power bound. Monotonicity gives $p_k\ge\int_k^{k+1}g(t)\,dt-d_k$ for every $k\ge1$. Insert this bound in the recurrence and compare with $mg(m)=\theta\int_{m-n}^m g(t)\,dt$ to get

$$
d_m\le \frac{\theta}{m}\sum_{k=m-n}^{m-1}d_k \qquad (m>n).
$$

In the sum over $m>n$ the coefficient of each $d_k$ is at most $\theta\log2$, since the reciprocals run from $\max(n,k)+1$ to $k+n$. Summing first to a finite upper limit, absorbing this contribution and then passing to the limit gives

$$
\sum_{k\ge1} d_k\le \frac{D_0}{1-\theta\log2}
 \le\frac{0.45r}{\Gamma(\theta)},\qquad
 \sum_{k>n} d_k\le\frac{\theta\log2}{1-\theta\log2}D_0
 \le\frac{0.311r}{\Gamma(\theta)}. \tag{2}
$$

## 4. The two endpoint bounds

We use four elementary estimates.

$$
0<a\le1,\qquad (1-a)/h\le\theta,\qquad
 \Gamma(\theta)\ge1+0.57r,\qquad 0\le\frac1{\Gamma(1+\theta)}-1\le0.54r .\tag{3}
$$

For the first two, $0<H_n-\log n-\gamma<1/(2n)$ and $e^{H_n}-ne^\gamma\le1$. The second inequality follows by direct evaluation at $n=1,2$ and for $n\ge3$ from $ne^\gamma(e^{1/(2n)}-1)\le 3e^\gamma(e^{1/6}-1)<1$. The function $t^\theta$ has derivative at most $\theta$ for $t\ge1$. Thus $(1-a)/h=(e^{H_n})^\theta-(ne^\gamma)^\theta\le\theta$. Convexity of $\log\Gamma$ and its tangents at 1 and 2 give $\Gamma(\theta)\ge e^{\gamma r}$ and $1\le1/\Gamma(1+\theta)\le e^{(1-\gamma)r}\le1+(e^{1-\gamma}-1)r$. The constants follow from $0.57<\gamma<0.58$.

**Left limits.** Since $\int_0^1g=1/\Gamma(1+\theta)$, equations (2) and (3) give, for every integer $m\ge1$,

$$
\begin{aligned}
 F(m/n)-\Pr(Y_1<m)
 &\le (1-a)F(m/n)+h\left(\frac1{\Gamma(1+\theta)}-1+\sum_{k\ge1}d_k\right)\\
 &\le h(\theta+0.54r+0.45r)\le h.
 \end{aligned}
$$

**Inclusive values.** When $1\le m\le n$, the chord bound for $\log\Gamma$ between $k$ and $k+1$ gives

$$
p_k\le k^{\theta-1}/\Gamma(\theta)\le\int_{k-1}^k g(t)\,dt\quad(1\le k\le m).
$$

Hence $\Pr(Y_1\le m)\le h+aF(m/n)$. When $m\ge n$, convexity of $g$ on $[n,\infty)$ and the trapezoidal inequality give

$$
\sum_{k>m} p_k\ge \int_m^\infty g(t)\,dt-\tfrac12 g(m)-\sum_{k>n}d_k.
$$

Since $F(m/n)\ge F(1)=c^\theta/\Gamma(1+\theta)\ge c$ and $g(m)\le1/\Gamma(\theta)$, the tail bound yields

$$
\frac{\Pr(Y_1\le m)-F(m/n)}h
 \le\theta(1-c)+\frac{1/2+0.311r}{1+0.57r}
 <1.
$$

Indeed the fraction is at most $1/2+0.026r$ and $c>0.55$. Between consecutive atoms the discrepancy is monotone. At the origin it equals $h$. This proves the theorem for $\ell=1$.

## 5. An arbitrary lower cutoff

Write $q_k=\Pr(Y_\ell=k)/h_\ell$. We have $q_0=1$ and $q_k=0$ for $1\le k<\ell$. Logarithmic differentiation gives the equality below for $k\ge\ell$.

$$
kq_k=\theta\sum_{j=\ell}^{\min(k,n)}q_{k-j}\le1+(k-\ell)/\ell=k/\ell.
$$

The inequality follows inductively from $q_i\le1/\ell$ at earlier positive indices and $\theta\le1$. For integers $m\ge\ell-1$ and $s\ge0$ it follows that

$$
\Pr(m-s<Y_\ell\le m)\le h_\ell s/\ell.
$$

For $s\le m$ the interval contains only positive integers. For $s>m$ its probability divided by $h_\ell$ is at most $1+(m-\ell+1)/\ell\le s/\ell$. Now take $s=Y_1-Y_\ell$, which is independent of $Y_\ell$ and has mean $\theta(\ell-1)$. Averaging and applying Section 4 gives

$$
\Pr(Y_\ell\le m)-F(m/n)\le h+h_\ell\theta(1-1/\ell)\le h_\ell.
$$

Here $h/h_\ell=e^{-\theta H_{\ell-1}}\le\ell^{-\theta}\le1-\theta(1-1/\ell)$ by convexity on $0\le\theta\le1$. For $0\le m<\ell-1$ use $\Pr(Y_\ell\le m)=h_\ell$. For the opposite sign use $Y_\ell\le Y_1$ and $h\le h_\ell$. Equality at zero completes the proof.

## 6. Distribution identities

The generalized Dickman law $\mu$ has Laplace transform

$$
L(s)=\exp\left(\theta\int_0^1(e^{-st}-1)\frac{dt}t\right)
$$

This is the transform of the sum of points of a Poisson process on $(0,1]$ with intensity $\theta\,dt/t$. The sum has finite mean $\theta$. Since $-L'(s)=\theta L(s)\int_0^1 e^{-st}\,dt$, uniqueness gives $x\mu(dx)=\theta(\mu*{\bf1}_{[0,1]}dt)(dx)$. Integration by parts gives

$$
\int_0^s\frac{1-e^{-u}}u\,du
 =(1-e^{-s})\log s-\int_0^s e^{-u}\log u\,du
 =\log s+\gamma+o(1)
$$

because $\Gamma'(1)=-\gamma$. Thus $L(s)\sim c^\theta s^{-\theta}$, ruling out an atom at zero. The convolution identity first gives absolute continuity away from zero and then a continuous version of the density there, satisfying $xf(x)=\theta(F(x)-F(x-1))$. On $0<x\le1$ this gives $F(x)=Kx^\theta$. Substitution into the Laplace transform gives $K\Gamma(1+\theta)=c^\theta$, as required.
