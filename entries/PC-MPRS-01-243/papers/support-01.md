# The logarithmic boundary case θ = 1 with nonzero shift

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-243](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-243) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

We use the notation of [the main paper](manuscript.pdf), Sections 1–6. Here $\theta=1,\ b\ne0,\ \sigma=\mathrm{sign}(b)$, and $c=e^{-\gamma}$.

**Theorem.** Set $D=(1-\kappa)/2$ and

$$
x_*=
 \begin{cases}
 b/(b+D),&b>0,\\
 1,&b<0.
 \end{cases}
$$

Then

$$
nd_n=c\left\{|b|L_n+\frac12+
 \sigma\left(l-\frac12-\kappa\log2+b+b\log x_*-(b+D)x_*\right)\right\}+o(1).
 \tag{A}
$$

In particular only the positively shifted Poisson case has its asymptotically maximizing sites strictly inside the density plateau. If $m_n$ indexes an interval attaining the supremum or an endpoint limit realizing it, $m_n/n\to x_*$.

## 1. A local inversion estimate

Here $f(x)=c$ on $0<x\le1$ and $xf'(x)=-f(x-1)$ on $x>1$. In particular $f$ decreases strictly thereafter, is Lipschitz on the positive half-line and extends by zero to a function of bounded variation on the real line. Use the expressions $R,U$ in Section 2 also at $\theta=1$ and $x>0$. They are bounded and uniformly continuous on every $[\epsilon,\infty)$ and vanish at infinity. Indeed for $v<\epsilon/2$ the numerator in $U$ is bounded by $C v^2$, and the remaining integral is nonsingular.

For each fixed $\epsilon>0$, uniformly at $x_m=(m+1/2)/n\ge\epsilon$, we claim

$$
n\{\Pr(nW_n\le m)-F(x_m)\}
   =bL_n f(x_m)+R(x_m)+U(x_m)+O_\epsilon(n^{-1/3}\log^2(2n)).
 \tag{B}
$$

Put $g(v)=e^{itv}-1,\ z=it$ and

$$
P(t)=\tfrac12 g(1)-(l-\tfrac12)z-bL_n z
       -b\int_0^1\frac{g(v)-zv}{v^2}\,dv
       -\kappa\int_1^2\frac{g(v)}{v^2}\,dv+\kappa z\log2.
$$

The Fourier transform with positive sign of $bL_n f+R+U$ is $\phi P/(-it)$. For the $U$ term Fubini is justified by

$$
\int_{\mathbb R}|F(x-v)-F(x)+vf(x)|\,dx
 \le\int_0^v\|f(\cdot)-f(\cdot-y)\|_1\,dy
 \le \operatorname{Var}(f)\,v^2/2,
$$

where $\operatorname{Var}$ denotes total variation. Inversion holds at every $x>0$ as a symmetric improper integral. In fact $|\phi'|\ll t^{-2}$ for $t\ge1$, by $\phi'/\phi=g(1)/t$, and

$$
|P|/t+|P'|\ll\log(2n)+\log(2+t).
$$

Integration by parts bounds the tail from $T\ge1$ by $O_\epsilon(\log(2nT)/T)$. The inversion follows by Cesàro inversion and convergence of the ordinary truncated integral.

Write $T=n^{2/3}$, $L=\log(2n)$ and $\psi_n=\phi_n\operatorname{sinc}(t/(2n))$. On $0\le t\le T$ a continuous choice of logarithm starting at zero gives

$$
\log\psi_n-\log\phi=P/n+E,\qquad
 |E'|\ll t L/n^2,\quad |E|\ll t^2 L/n^2. \tag{C}
$$

Here are details of the derivative estimate.

* Differentiating the unshifted sum/integral difference for $\sum g(j/n)/j$ gives $i g(1)n^{-1}(e^{it/n}/(e^{it/n}-1)-n/(it))$. The factor in parentheses is $1/2+O(t/n)$. Removing $j<l$ costs the derivative of $-(l-1)z/n$ with error $O_l(t/n^2)$.
* The shift gives exactly $-b L_n z/n-b\sum_{j=l}^n (g(j/n)-zj/n)/(j(j+b))$. Replace $1/(j(j+b))$ by $1/j^2$. The derivative error is $O(\sum j^{-3}(j/n)\min(tj/n,1))=O(tL/n^2)$. The Bernoulli quadratic term similarly becomes $-\kappa\sum g(j/n)^2/(2j^2)$. The derivative of its discarded cubic and higher terms is $O(\sum j^{-3}(j/n)\min(tj/n,1)^2)$, bounded by the same expression. All expansions apply since $|g(j/n)/(j+b)|=O(t/n)$ uniformly.
* For either sum, after differentiation and taking out the factor $1/n$, the rectangle-rule integrands are constant multiples of $g(v)/v$ or $e^{itv}g(v)/v$. Each has supremum $O(t)$ and variation $O(t(1+\log(2+t)))$ on $[0,1]$. To check variation, bound the derivative by $O(t^2)$ using $g(v)/v=it\int_0^1e^{itvy}dy$ up to $v=1/t$, and by $O(t/v)$ beyond. Thus restoring finitely many missing summands and integrating costs $O(t L/n^2)$ in the original scale. Finally

$$
\tfrac12\int_0^1 g(v)^2\,dv/v^2
   =\int_1^2 g(v)\,dv/v^2-z\log2,
$$

by starting at a positive lower cutoff. The logarithm of the sinc factor also has derivative $O(t/n^2)$. This proves (C).

Put $H=n(\psi_n-\phi)-\phi P$. Exponentiating (C) gives

$$
|H|\ll |\phi|\,t^2L^2/n,\qquad
 |H'|\ll (|\phi'|t^2+|\phi|t)L^2/n.
$$

In particular the integral of $|H/t|$ on $[0,1]$ is $O(L^2/n)$, and on $[1,T]$ the endpoint bounds and the integral of the absolute derivative of $H/t$ are $O(TL^2/n)$. Integration by parts against $e^{-itx}$, $x\ge\epsilon$, gives the desired central error.

On $1\le t\le\pi n$,

$$
|\phi_n'(t)|\ll (1+t)^{-1}((1+t)^{-1}+L/n).
 \tag{D}
$$

To see this, leave a fixed initial block of factors undivided so any zeros are harmless. Its derivative is $O(1/n)$ and the remaining characteristic function satisfies (3) by the same proof. For the remaining factors the logarithmic derivative equals $i n^{-1}\sum e^{itj/n}+O(L/n)$ since $j/(j+b)=1+O(1/j)$ and the Bernoulli denominators are $1+O(1/j)$, uniformly away from zero. The geometric sum proves (D). Hence for $T\le t\le\pi n$, integrating $n(\psi_n-\phi)/t$ once by parts costs $O_\epsilon(n/T^2+L/T)$, including endpoints. Beyond $\pi n$ the $\phi$ term costs $O_\epsilon(1/n)$ the same way.

For $t=2\pi kn+v,\ |v|\le\pi n,\ k\ge1$, periodicity gives the same bounds for $\phi_n,\phi_n'$ with $1+|v|$ in place of $1+t$, including $|v|<1$ by the bounded first moment. The factor $n\operatorname{sinc}(t/(2n))/t$ is $O(|v|/(k^2 n))$ with derivative $O(1/(k^2 n))$. Thus the endpoints and the integral of the absolute derivative of $n\psi_n/t$ on this interval are $O(L/(k^2 n))$. Summing the integration-by-parts bounds and using conjugation on the negative half-line proves (B) by the smoothed inversion in the main note.

## 2. Ruling out the origin and taking the maximum

Let $V_m$ be defined by the product in Section 2 at $\theta=1$, valid with the same proof. For all $m\le n$ exact coefficient comparison gives

$$
n\Pr(nW_n\le m)=K_n V_m,\qquad
 K_n=n e^{\gamma-H_n}\prod_{j>n}\big(e^{1/j}\Pr(Z_j=0)\big)^{-1}
      =1+O(1/n).
$$

Indeed factors above $n$ contribute only their constant term through degree $m$, and the deterministic factor, if present, is at $l\le n$. Apply (B) at $n=2m$ for large $m$. As $x_m\to1/2$ and $L_n=\log n+O(1)$, this gives

$$
V_m=c(m+b\log m)+O(1).
$$

Consequently for $m\le n/2$ both endpoint errors multiplied by $n$ are $c b\log(m+1)+O(1)$, uniformly including $m=0$. Sites with $m/n\to0$ therefore cannot compete with any fixed point strictly inside the plateau, since $\log(n/(m+1))\to\infty$. All maximizing sites lie above some fixed positive fraction of $n$.

For the remaining sites replacing $F(x_m)$ with the two endpoints adds $\pm f(x_m)/2+O_\epsilon(1/n)$ to the signed errors in (B). Thus after subtracting $c|b| L_n$, the limiting maximum is

$$
\max_{0<x\le1}\{ c/2+\sigma(R(x)+U(x))\}.
$$

Indeed on compact sets away from the plateau the loss in the leading term diverges uniformly, and both $f$ and the bounded terms tend to zero at infinity. On sequences tending to the plateau the leading loss is nonnegative, while every positive plateau point is approached by centers within the plateau. Direct integration for $0<x\le1$ gives

$$
(R(x)+U(x))/c=l-\tfrac12-\kappa\log2+b+b\log x-(b+D)x.
$$

After multiplication by $\sigma$, the second derivative is $-|b|/x^2$. The unique maximizer is as stated in (A), completing the proof.

## 3. The constant for the actual Quickselect count

Use the independent representation in [Hwang and Tsai, Proposition 3, equation (6)](https://staff.stat.sinica.edu.tw/chonghi/Papers/Quickselect_and_Dickman_function.pdf#page=8). For $N=n-2$ let $S=NW_N$ with $l=1$, $b=2$, $\kappa=1$. Then $C_{n,1}/n-1$ has the law of $(S-1)/n$. We claim

$$
 n\,d_{\rm K}(C_{n,1}/n-1,D_1)
   =c(2\log n+2\gamma+1-\log 2)+o(1).
$$

In fact compare the inclusive cdf at $S=m$ to the two continuous endpoints $(m-1)/n$ and $m/n$. With $x=(m+1/2)/N$ their distances to the left of $x$ are $(2x+3/2)/n$ and $(2x+1/2)/n$. On every compact positive interval, (B) therefore gives the signed errors multiplied by $n$ as

$$
 2(H_n-3/2)f(x)+R(x)+U(x)+(2x+1\pm1/2)f(x)+o(1).
$$

Here $L_N=H_n-3/2$ and replacing $n/N$ by one costs $O(\log n/n)$. The preceding origin bound still excludes $m/n\to0$ because the extra displacement there costs only $O(1)$ on this scale. The negative half-line before the first atom contributes zero. For $x\to\infty$ the extra cost is $o(1)$ since the smaller endpoint is at least $x/2$ for large $n$ and $xf(x/2)\to0$ by the delay identity. The leading term again restricts maximizing sequences to the plateau in the limit. The larger positive correction uses the plus sign. Divided by $c$, the bounded term there is

$$
 5/2-\log 2+2\log x-2x+2x+3/2=4-\log 2+2\log x.
$$

It has its unique maximum at one, and centers approaching one from below realize the bound. Adding the leading term proves the claim. The [pivot recurrence check](../rechecks/pivots.py) verifies the distributional normalization independently on finite examples.
