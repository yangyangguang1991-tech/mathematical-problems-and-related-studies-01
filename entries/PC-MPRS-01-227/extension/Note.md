# A bound on positive deviations from the jump process

Yang-Guang Yang · [ORCID 0000-0001-9236-7544](https://orcid.org/0000-0001-9236-7544)

Mathematical Problems and Related Studies, Volume I · [PC-MPRS-01-227](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-227) · v1.0.0

[Local article](../papers/manuscript.pdf) · [Exact calculation](verify227.py) · [Expected output](expected.txt)

**Abstract.** In the positive deviation problem of the accompanying article, the constant satisfies
$$
                  \frac12\le C_+\le \frac{69}{125}.
$$
The estimate uses the disjoint intervals that a Poisson path passes over when it jumps. The resulting concentration inequality applies even if the process has infinitely many small jumps. A bound for the mass of a weighted set along the interpolation of the intensities narrows the range needed in the final convex comparison. A time-dependent estimate for the reflected deficit sharpens the comparison. We prove the sharp bound $1/2$ when the control stays at or above $1/2$ and then at or below $1/2$ on the first half. Either part may be empty. A more general criterion applies even to our atomless counterexample to a pointwise strengthening. For arbitrary oscillations between $1/5$ and $4/5$ on the first half we obtain a strict upper bound of $479/960$. The bound $1/2$ also holds with the sole additional condition $\chi\ge1/5$ on the first half. The unrestricted optimum remains open.

## 1. Formulation

Let $T>0$, let $0\le\chi\le1$ be measurable on $(0,T]$, set $b=1-\chi$ and put $B_t=\int_0^t b$, $B=B_T$. Denote by $S_s$ the sum of the points in $(0,s]$ of a Poisson process of intensity $\chi(y)\,dy/y$. Its mean is at most $s$, so the sums are finite almost surely. Write $P_s$ for its law, $\mu=e^\gamma T P_T$, $F(t)=\mu([0,t])$ and $g=d\mu/dt$ on $(0,T]$. Here $\gamma$ is Euler's constant.

We consider
$$
 C_+=\sup\frac{\int_0^T h(t)(1-g(t))\,dt}{B+\int_0^T h(t)\,dt},
 \qquad 0\le h\le1,
$$
over all these data with positive denominator. This specifies the continuous quantity independently of the arithmetic reduction in Sections 2–5 of the article. Taking $\chi=0$, $h=1$ gives the lower bound. Maximization over $h$ pointwise reduces the upper bound to
$$
               \int_0^T(a-g(t))_+\,dt\le(1-a)B,\qquad a=0.448. \tag{1}
$$
All finite decimals denote exact rationals.

The identity $xP_s(dx)=(\chi\mathbf1_{(0,s]}\,dy)*P_s$ follows by differentiating the Poisson Laplace transform. In particular the law on the positive axis has a density $f_s$ with
$$
 x f_s(x)=\int \chi(x-y)\mathbf1_{\{0<x-y\le s\}}\,P_s(dy).
$$
We take the integrand to vanish off the indicated range. For $0<t\le T$ set $v=F(t)$, $z=tg(t)$. Then almost everywhere
$$
 z=\int_{[0,t)}\chi(t-y)\,\mu(dy),\qquad
 v-z=\int_{[0,t)} b(t-y)\,\mu(dy). \tag{2}
$$
These integrals include any atom at zero. Consequently $F(t)/t$ is nonincreasing. For $\chi=1$ it is constant and equals one. In detail, there is no atom at zero and the density is constant on $(0,T)$. The Laplace transform of $\mu$ at $w$ is then
$e^\gamma T\exp(-\int_0^{wT}(1-e^{-y})\,dy/y)$, asymptotic to $1/w$ by [DLMF 6.2.4](https://dlmf.nist.gov/6.2#E4). The contribution from $[T,\infty)$ is exponentially small. Thinning the full process gives $F(t)\ge t$. In particular (1) holds for $B=0$. Scaling time, position and total mass by $1/B$ reduces the proof to $B=1$.

## 2. Two estimates for the mass up to a cutoff

For the process stopped at $t$, with normalization $e^\gamma t$, replace the intensity numerator by $1-\theta b$ and denote the cumulative mass by $F_\theta$. Set $f(\theta)=F_\theta(t)/t$ and $r=B_t/t$. First suppose $b$ vanishes near zero. Adding a Poisson increment and keeping the terms with zero and one point gives
$$
 f'(\theta)=\frac1t\int_0^t \frac{b(y)}y
                    \{F_\theta(t)-F_\theta(t-y)\}\,dy . \tag{3}
$$
The increment has finite intensity proportional to the change in parameter, so the omitted probability is quadratic. By (2), the logarithmic derivative of $F_\theta(x)$ lies between $(1-\theta)/x$ and $1/x$. Integration gives
$$
 (1-y/t)F_\theta(t)\le F_\theta(t-y)
        \le (1-y/t)^{1-\theta}F_\theta(t).
$$
Using $1-(1-X)^{1-\theta}\ge(1-\theta)X$ yields
$$
 r(1-\theta) f(\theta)\le f'(\theta)\le r f(\theta),
 \qquad e^{r(\theta-\theta^2/2)}\le f(\theta)\le e^{r\theta}. \tag{4}
$$
The bounds for $f$ extend by setting $b=0$ on shrinking initial intervals. The mean change in the sum tends to zero and $t>0$ has no atom. The measure $\mu$ restricted to $[0,t]$ is the stopped measure at $\theta=1$ multiplied by $A_t=\exp(\int_t^T b(s)\,ds/s)$, by independence and the absence of points above $t$ on this event. In particular
$$
              1\le F(t)/t=A_t f(1)\le \exp(1/t). \tag{5}
$$

## 3. A loss in the path estimate

For every Borel set $E$, differentiation of $sP_s(E)$ and integration give
$$
 \frac{\mu(E)}{e^\gamma}=
 \int_0^T b(s)P_s(E)\,ds+\int_0^T\chi(s)\Pr(s+S_s\in E)\,ds. \tag{6}
$$
On $[\varepsilon,T]$ this follows by conditioning on the initial sum and differentiating the absolutely convergent Poisson series for the increments. The initial term is bounded by $\varepsilon$. On $(0,T]$ the second measure has density $k$ between zero and one. Indeed, along each path $s+S_s$ increases by at least the increase of $s$, so time spent in a set is at most its length. Thus $\mu(E)\le e^\gamma(B+|E|)$ in any normalization of the budget with $\mu=e^\gamma T P_T$.

We prove the stronger estimate
$$
      \int W\,d\mu\le d=3.485
      \quad(0\le W\le1,\ \int_0^T W(t)\,dt\le1,\ B=1) \tag{7}
$$
for functions on $[0,T]$, allowing $W(0)=1$. Extend $k$ by zero outside $[0,T]$ and, if necessary, extend $W$ to the right so its Lebesgue integral is one. The mass in (7) is only taken on $[0,T]$. By (6) it suffices to bound the loss $\int W(1-k)$ from below.

**Intervals passed over at jumps.** When there is a point at $s$, the path passes over the interval from $s+S_{s-}$ to $2s+S_{s-}$. The interiors of these intervals are disjoint and missed by the path. Consequently for almost all $t\in(0,T]$,
$$
 1-k(t)\ \ge\ \int_0^T\frac{\chi(s)}s
          \Pr(s+S_s<t<2s+S_s)\,ds. \tag{8}
$$
To see this, integrate over any Borel set of positions and take expectations of the total lengths missed there. For each path, the occupation measure with weight $\chi$ is bounded by Lebesgue measure and gives zero mass to the union of the skipped open intervals. For points above $\varepsilon$, condition on the smaller points. In the Poisson series designate the jumping point in turn. The number of choices cancels one factorial factor, leaving the intensity at $s$ times the law of the sum of the other points below $s$. Deterministic $s$ has no point almost surely. Letting $\varepsilon$ decrease to zero gives (8) by monotone convergence.

At a position $u=s+S_s$, the contribution to $k(u)$ from $s\le u/3$ is at most $0.18$. Indeed, for $x=u-s\ge2s$, the formula for $f_s$ implies
$$
 x f_s(x)\le\Pr(S_s\ge x-s)\le\Pr(S_s\ge s)
                  \le 1-e^{-\gamma}<0.44.
$$
The last comparison is with the full process stopped at $s$. There is no atom at $s>0$. Integration gives $0.44\int_0^{u/3}ds/(u-s)=0.44\log(3/2)<0.18$. An atom of $S_s$ at zero contributes only at $u=s$, outside this part.

If $3t/4<u<t$ and $s>u/3$ then $t-u<s$, and $1/s\ge1/u$ since $u\ge s$. Restricting (8) to this range in the joint measure $\chi(s)\,ds\,\Pr(s+S_s\in du)$ gives
$$
 1-k(t)\ge\int_{3t/4}^t (k(u)-0.18)_+\,\frac{du}{u}. \tag{9}
$$

**Summing the losses.** Take $R=2.08$ and the disjoint intervals $I_j=(3r_j/4,r_j]$ with $r_j=R(3/4)^j$ for $j\ge0$. Let $w_j=\int_{I_j}W$, $L_j=\int_{I_j}W(1-k)$. In (9) restrict the integral to $u\in I_j$ with $u<t$, insert the weight $W(u)$, and replace $1/u$ by $1/r_j$ before dropping the positive part. This gives
$$
 r_j L_j\ge 0.82\,w_j^2/2-w_j L_j.
$$
For $t>T$ in the extension the same restricted inequality holds because $1-k(t)=1$ and $w_j/r_j\le1/4$. For $t\le T$ the triangular double integral of $W(u)W(t)$ is exactly $w_j^2/2$ and the term involving $1-k(u)$ costs at most $w_jL_j$.

Write $\delta=\int_R^\infty W$. Cauchy–Schwarz and $\sum_j r_j=4R$ imply
$$
 \sum_j L_j\ge\frac{0.82(1-\delta)^2}{2(4R+1)}.
$$
By (6), (2) and (5), almost everywhere on $(R,T]$,
$k(t)\le e^{-\gamma}g(t)\le e^{1/R-\gamma}<0.91$.
Thus the total loss is at least
$$
 \frac{41}{932}(1-\delta)^2+0.09\delta\ge\frac{41}{932}.
$$
Formula (6) now gives (7), since $e^\gamma(2-41/932)<3.485$. Scaling (7) to a stopped process with budget $B_t>0$ and using $W(y)=b(t-y)$ on $0\le y<t$ bounds the second integral of (2) by $A_t d B_t$. For $B_t=0$ the stopped measure has constant density and no atom, so the same bound holds. In particular $v-z\le d$ for the full process, by (7) directly.

**A bound that decreases with the horizon.** The concentration bound (7) treats all sets of a given length alike. For the reflected weight $W(y)=b(t-y)$ on $0\le y<t$ we can use the location of the deficit in both terms of (6). First stop at $T=t$, normalize $B_t=1$ by scaling and denote this normalized horizon by $w$. Use $c_0=1.7811$, $h_0=1.733$, so $e^\gamma<c_0$ and $e^{1/h_0}<c_0$.

For $w>1+h_0$ and $0\le r\le1$ define
$$
 D(w,r)=
 \begin{cases}
 c_0+\max\left(e^{1/(w-1-r)},\dfrac{c_0(1+r)}{w-h_0}\right),
       & 1+r+h_0\le w,\\
 2c_0,& 1+r+h_0>w .
 \end{cases}
$$
This is nonincreasing in $w$. Put $D_*(w)=\min(d,\int_0^1D(w,r)\,dr)$ for $w>1+h_0$ and $D_*(w)=d$ otherwise. We claim that the reflected mass in the normalized process is at most $D_*(w)$.

Indeed (6) applied to the process stopped at $s$ gives
$$
          \mathbb E W(S_s)\le\min(1,(1+B_s)/s).
$$
Here $W(y)=b(w-y)$ on $[0,w)$ and is zero elsewhere. The estimate holds even for the part above $s$, since the path spends at most one unit of weighted time in $W$ on the whole line. In the second term of (6) for the process stopped at $w$, use $e^\gamma k(y)\le\min(c_0,g(y))\le\min(c_0,e^{1/y})$ and substitute $s=w-y$. Thus the mass is at most
$$
  \int_0^w b(s)\left[c_0\min(1,(1+B_s)/s)
          +\min(c_0,e^{1/(w-s)})\right]\,ds .
$$
For fixed $r=B_s$ the bracket is at most $D(w,r)$ when $w>1+h_0$. Only the first case needs proof. Below $1+r$ use the upper bound for the second term at $1+r$. Above $w-h_0$ use the upper bound for the first term at $w-h_0$. Between those two points the bracket is the sum of $c_0(1+r)/s$ and $e^{1/(w-s)}$, a convex function of $s$. Its endpoint values give the stated maximum. Integrating by the substitution $r=B_s$ proves the claim, using (7) as well.

For the original process with $B=1$ and $B_t>0$, rescaling the stopped process and accounting for the absence of later points now give
$$
               v-z\le A_t B_t D_*(t/B_t). \tag{9a}
$$
In particular $v-z\le D_*(t)$ when $t\ge1$. Indeed $A_t\le1+(1-B_t)/t$, by placing the remaining deficit immediately after $t$ to maximize $\int_t^T b(s)\,ds/s$. Thus $A_t B_t\le1$ for $t\ge1$, and $D_*$ is nonincreasing. For $B_t=0$ the reflected mass vanishes for almost every such $t$.

**Rational evaluation.** For $w>1+h_0$ let $l=\min(1,w-1-h_0)$. On $[0,l]$ the integrand $D(w,r)$ is convex in $r$. Use the trapezoidal upper sum with 32 equal subintervals, adding $2c_0(1-l)$. At each node use
$$
      e^x\le \sum_{j=0}^9 x^j/j!+2x^{10}/10!\qquad(0\le x\le1)
$$
by the geometric bound on the tail. Round the resulting sum up to a multiple of $10^{-6}$, then take the minimum with $d$. Denote this upper bound for $D_*(w)$ by $D^+(w)$.

## 4. The range that contributes

Put $u=t/v$. Then $0<u\le1$ and almost everywhere $u'=(v-z)/v^2\ge0$. We claim
$$
                 u\le U=0.8443\quad\text{almost everywhere on }\{g<a\}. \tag{10}
$$

We first give a concentration estimate that takes account of the parameter $\theta$ in Section 2. Write $G=F_\theta$ for the cumulative mass of the stopped process, using the cutoff near zero in (3). Extend the numerator of the intensity by one above $t$ if a larger stopping point is needed. Increasing the stopping point in this way preserves $G$ on $[0,t]$ by independence and the normalization. Let $q=1-\theta$ for $0<\theta<1$. Equation (2) gives
$$
 q\le\alpha(x)=xG'(x)/G(x)\le1.
$$

**A weighted concentration estimate.** For $0\le W\le1$ let $L(x)=\int_0^x W(y)\,dy$. Then
$$
 \int_{[0,x]} W\,dG\le G(x)\left(\frac{L(x)}x\right)^q. \tag{10a}
$$
To prove this, first take $W$ bounded below by a positive constant. Set $s=L(x)/x$. The derivative on the right, multiplied by $x/G(x)$, is
$$
             (\alpha-q)s^q+q s^{q-1}W(x).
$$
This is at least $\alpha W(x)$. Both expressions are affine in the last weight. At weight zero the assertion follows from $\alpha\ge q$. At weight one it follows from
$1-s^q\le q s^{q-1}(1-s)$ and $\alpha\le1$. Integrate from a positive lower limit and let it decrease to zero. The process has no atom at zero since its numerator is at least $q>0$ near zero. Now replace the weight by $\max(W,\varepsilon)$ and use bounded convergence.

Suppose $B_t>0$, $\int W\le B_t$ and $W$ is supported on $[0,t]$. Put $R_0=2B_t$ and $s=L(R_0)/R_0$. Above $R_0$ we have $G'(x)\le G(R_0)/R_0$ almost everywhere. Applying (10a) up to $R_0$ and using (4) at that cutoff gives
$$
 \int W\,dG\le \frac{G(R_0)}{R_0}\{B_t+R_0(s^q-s)\}
 \le B_t e^{\theta/2}\bigl(1+2\theta q^{q/\theta}\bigr).
$$
Indeed, the budget up to $R_0$ plus that between $R_0$ and the stopping point is $\theta B_t$, and the omitted tail contributes at most its budget divided by $R_0$ to the logarithm of the normalization. The maximum of $s^q-s$ on $[0,1]$ is $\theta q^{q/\theta}$. The elementary estimate following (6) gives the additional bound $c(1+\theta)B_t$ with $c=1.782$. Use the smaller coefficient
$$
 C(\theta)=\min\bigl(c(1+\theta),\,e^{\theta/2}(1+2\theta(1-\theta)^{(1-\theta)/\theta})\bigr).
$$
Use the continuous limits at the endpoints. The function is nondecreasing, since $\max_{0\le s\le1}(s^{1-\theta}-s)$ is nondecreasing. We use
$$
 \int_0^1 h C(h)\,dh<1.30,\qquad
 \int_0^1 h(1-h) C(h)\,dh<0.345. \tag{10b}
$$
Divide $[0,1]$ into 128 equal intervals and replace only $C$ by its upper bound at the right endpoint of each. At $h=j/128$ with $1\le j<128$ the program rounds $(1-h)^{(128-j)/j}$ upwards to a multiple of $10^{-8}$ by comparing integer powers. At $h=1$ it uses $2c$. The polynomial factors are integrated exactly.

**Applying the estimate.** Take $W(y)=b(x-y)$ on $0\le y<x$ and zero elsewhere, for $x\le t$. Thus
$$
 G(x)-xG'(x)\le\theta C(\theta)B_t
$$
almost everywhere by (2). For $B_t=0$ this also follows directly from the constant density. Integration of $(G(x)/x)'$ between $t-y$ and $t$ gives
$$
 G(t)-G(t-y)\ge(y/t)\{G(t)-\theta C(\theta) B_t\}.
$$
By (3),
$$
 f(x)\ge1+r\int_0^x f(h)\,dh-r^2\int_0^x h C(h)\,dh .
$$
Substitute this inequality once into itself at $x=1$. Bound the remaining occurrence of $f(h)$ below by $1+r(h-h^2/2)$ from (4). Since $\int_0^1(1-h)(h-h^2/2)\,dh=1/8$, (10b) gives
$$
 f(1)\ge Q(r)=1+r-0.8r^2-0.22r^3 .
$$
The cutoff near zero is removed as for (4). For $0<r\le0.2295$, (9a) gives $g(t)\ge A_t(Q(r)-rD_*(1/r))$. Use
$$
            D_*(1/r)\le D^+(1/0.2295)<3.21 .
$$
The polynomial $Q(r)-3.21r$ decreases to a value greater than $a$ on this interval. For $B_t=0$ the normalized stopped density is one on $(0,t)$ and (2) gives $g(t)\ge1$ almost everywhere on this set. For $0.2295\le r\le0.34$ concavity gives $Q(r)>1/U$ by the endpoints. For $r\ge0.34$ use $f(1)\ge e^{r/2}>1/U$. Since $1/u=A_t f(1)$, this proves (10).

## 5. Convex comparison

For $K>0$ let $\mu_K$ consist of the first $K$ units of mass of $\mu$ from the left, or all of $\mu$ if smaller. Split an atom if necessary. For almost every $t>0$ the mass up to $t$ is $\min(K,v)$. Restrict the integral for $z$ in (2) to this submeasure and integrate in the opposite order. Since the translated deficit has integral at most one,
$$
 \int_0^T\big((K-z)_+-(K-v)_+\big)\,dt
 =\int_0^T(\min(K,v)-z)_+\,dt\le K.
$$
Every nonnegative decreasing piecewise linear convex function $\phi$ that vanishes eventually is a finite nonnegative linear combination of these hinges, with coefficients given by the slope increases. Hence
$$
            \int_0^T(\phi(z)-\phi(v))\,dt\le\phi(0). \tag{11}
$$

Take $x_1,\ldots,x_5$ in order from $(0.768,0.85,0.92,0.99,1.08)$ and set $m=ax_1/2=0.172032$. Let
$$
 \phi(y)=\max\left(0,\ \max_{1\le i\le5}
       \left\{\frac{2m}{x_i}-\frac md-\frac{my}{x_i^2}\right\}\right).
$$
Its five oblique lines are tangents to $m/y-m/d$. They end in order at $K_i=2x_ix_{i+1}/(x_i+x_{i+1})$ for $i<5$ and $K_5=2x_5-x_5^2/d$. Put $K_0=0$. The intercept is $\phi(0)=a-m/d$.

We construct a nonnegative step function $M$ on $[0,U]$ such that, almost everywhere on the contributing set,
$$
                a-g(t)\le\phi(z)-\phi(v)+M(u)u'. \tag{12}
$$
Require $M\ge m$. For $v\le m$, the final term alone is at least $1-z/v\ge a-g(t)$. For $m\le v\le K_5$ the tangent inequality and $K_5<d$ give $v(a+\phi(v)-\phi(0))\le m$. With $L=m/x_1^2$, the Lipschitz constant of $\phi$, the convex function $vL+m/v$ is at most $1/U$ by the two endpoints. Thus
$$
 v(a-g+\phi(v)-\phi(z))\le m+z(vL-1/u)\le m(1-z/v),
$$
as required.

For $v\ge K_5$ write $q=a-\phi(z)$. Then $0<q<1/u$ and $z/v=ug<aU<1$. At fixed $z,u$ the function
$$
 \frac{qv^2-vz/u}{v-z}
   =qv+(q-1/u)z+(q-1/u)\frac{z^2}{v-z}
$$
is increasing in $v$. If $v-z\le D$ and $u\le h$, the left side is at most
$$
             R_{D,h}(z)=\frac{(a-\phi(z))(D+z)^2-z(D+z)/h}{D}.
$$
This bounds the value of $M(u)$ needed in (12).

**A finite set of comparisons.** Partition $[0,U]$ using $0$, $0.735$, then 192 equal steps from $0.735$ to $U$. Write $[p,h]$ for a resulting interval. Divide every $[K_{i-1},K_i]$ into eight equal subintervals $[l,r]$. On each rectangle in the $(u,z)$ plane take $D=d$ when $p=0$. Otherwise take
$$
 D=\min\left(d,\ \min_{0\le j\le140}
        \max\{D^+(w_j),w_j/p-l\}\right),
       \qquad w_j=(325+j)/100 .
$$
Indeed if $t=uv\ge w_j$ then (9a) gives $v-z\le D_*(w_j)$. If $t<w_j$ then $v-z<w_j/p-l$. The same upper bound holds for all $z\ge l$ in the given $u$ interval.

For each rectangle the rational check verifies
$$
       D R_{D,h}''(z)/2
          \ge a-\phi(l)+2(m/x_i^2)(D+l)-1/h>0
$$
in its interior. Thus it suffices to take the two endpoint values. For $z\ge K_5$, use the $D$ from the last rectangle of the same row. There $R_{D,h}$ decreases because $2a<1/U$. In each row take the maximum of $m$ and the 80 endpoint values, rounded up to a multiple of $10^{-6}$, as $M$ on that row. At a shared endpoint use the larger adjacent value. This proves (12).

Integrate (12) over $\{g<a\}$. For the nonnegative first difference use (11). The nondecreasing function $u$ is absolutely continuous away from zero. Integrating $M(u)u'$ on the part where $u\le U$, then taking the lower endpoint down to zero, costs at most the area under $M$ on $[0,U]$. Summing the rational rectangle bounds gives
$$
 \int_0^T(a-g(t))_+\,dt
 \le \phi(0)+\int_0^U M(y)\,dy <0.55195<0.552.
$$
Restoring the scale gives (1).

## 6. A limitation of a pointwise comparison

The proposed sharp bound is equivalent to
$$
        \int_0^T\min(1,2g(t))\,dt\ge \int_0^T\chi(t)\,dt .
$$
Section 10B of the companion article obtains the sufficient comparison $2g\ge\chi$ under a condition on the atom at zero. We give an atomless example in which every initial interval retains at least half its length, yet the pointwise comparison fails on an interval of positive length.

Take $T=5.01$ and let $\chi$ be the indicator of
$$
          (0,1]\ \cup\ (2,7/2]\ \cup\ (5,5.01].
$$
Checking the endpoints of the intervals and gaps gives $\int_0^s\chi\ge s/2$ for every $0<s\le T$. The full intensity near zero precludes an atom.

Let $\rho$ be the density of $e^\gamma P_1$ for the full process on $(0,1]$. Thus $\rho=1$ on $(0,1]$ and $x\rho(x)=\int_{x-1}^x\rho(y)\,dy$ for $x>1$. The latter identity gives a continuous version and $x\rho'(x)=-\rho(x-1)$ for $x>1$, so this Dickman function decreases. Set $\rho(0)=1$ and $\rho(x)=0$ for $x<0$.

The Poisson series for the other two intervals has prefactor $T\exp(-\int_1^T\chi(y)\,dy/y)=20/7$ relative to $\rho$. At $t=5$ only zero, one or two points in $(2,7/2]$ can contribute. With two points the remaining argument of $\rho$ is at most one. Thus
$$
 g(5)=\frac{20}7\left(
 \rho(5)+\int_2^{7/2}\frac{\rho(5-u)}u\,du+
 \frac12\int_2^3\frac{\log((5-u)/2)}u\,du\right)<0.49 .
$$
For a rational upper bound set $N=500$, $S=10^9$, $R_j=S$ for $0\le j\le N$ and
$$
        R_j=\left\lceil\frac1j\sum_{k=j-N}^{j-1}R_k\right\rceil
                      \qquad(N<j\le5N).
$$
The integral identity and the left endpoint sum give $\rho(j/N)\le R_j/S$ by induction. On $[i/N,(i+1)/N]$ the single-point integral contributes at most $R_{5N-i-1}/(iS)$. For the two-point integral including its factor $1/2$, use the left endpoint bound $\log(1+y)/(2i)$ with $y=(3N-i)/(2N)$. Replace the logarithm by its alternating sum through degree five. The resulting upper bound for $g(5)$ is at most $0.489139$.

For $5<t\le5.01$ the contributions already present at five cannot increase, by monotonicity of $\rho$ on the nonnegative axis. A single point in the last interval adds at most $0.01/5$ inside the parentheses. Newly contributing ordered pairs from the middle interval lie in $5<u+v\le5.01$ with $2<u,v\le3.01$. Their area is at most $1.01\cdot0.01$ and $1/(uv)\le1/4$. No further terms occur. It follows that
$$
       g(t)\le0.489139+\frac{20}7
         \left(\frac{0.01}{5}+\frac{1.01\cdot0.01}{8}\right)
         <\frac12 .
$$
Thus the prefix condition does not imply the pointwise bound. The next section treats the integral for this example.

## 7. A sharp bound from an initial interval

Return to arbitrary $B$. Write
$$
 q(t)=\min(1,2g(t)),\quad L(x)=\int_0^x q(t)\,dt,\quad
 D(x)=x-L(x),\quad C(x)=\int_0^x\chi(t)\,dt .
$$
For a fixed control, the bound $1/2$ for every $h$ is equivalent to $D(T)\le B$.

**Theorem.** Choose $0\le r\le T$ with $K=F(r)>0$. Suppose that
$$
 \Delta=L(r)-\frac{2}{K}\int_0^r y g(y)\,dy\ge0,\qquad
 2K\ge T\quad\text{or}\quad K\ge B+\tfrac12 L(r). \tag{13}
$$
In (13) the moment condition is required in either case. Let $Y$ have distribution $\mu|_{[0,r]}/K$, including any mass at zero. Then
$$
 L(T)\ge C(T)+\Delta+\mathbb E\int_{T-Y}^T b(s)\,ds . \tag{14}
$$
In particular, the sharp bound holds if some $s\in[0,T/2]$ satisfies $\chi\ge1/2$ on $(0,s)$ and $\chi\le1/2$ on $(s,T/2)$ almost everywhere. On the second half any $0\le\chi\le1$ is allowed.

**Proof.** Extend $\chi$ by zero outside $(0,T]$ and put $w(t)=\mathbb E\chi(t-Y)$. Equation (2) gives $tg(t)\ge K w(t)$ with equality for almost all $t\le r$. Thus $q\ge w$ up to $\min(2K,T)$, since $0\le w\le1$. For $r\le x\le T$, Fubini's theorem gives
$$
 \int_0^x w(t)\,dt=\mathbb E C(x-Y)
   = C(x)-\mathbb EY+\mathbb E\int_{x-Y}^x b(s)\,ds .
$$
The integral of $w$ up to $r$ is $K^{-1}\int_0^r t g(t)\,dt=\mathbb E Y$ by the equality on this interval. Consequently
$$
 L(x)=C(x)+\Delta+\mathbb E\int_{x-Y}^x b(s)\,ds
                     +\int_r^x(q(t)-w(t))\,dt . \tag{15}
$$
As $K\ge r$, this proves (14) when $2K\ge T$.

Now let $2K<T$ and $2K\ge 2B+L(r)$. For $t>2K$ the part of (2) above $r$ gives
$$
 \begin{aligned}
 2t g(t)&\ge 2K w(t)+\int_r^t\chi(t-y)q(y)\,dy\\
 &\ge 2K w(t)+t-L(r)-D(t)-B\\
 &\ge t w(t)-(D(t)-B)_+ .
 \end{aligned}
$$
The second line uses $\chi(t-y)q(y)\ge q(y)-b(t-y)$. The last uses $2K\ge 2B+L(r)$ and $(t-2K)(1-w(t))\ge0$. Hence $q(t)\ge w(t)-(D(t)-B)_+/t$. By (15) and $x-C(x)\le B$,
$$
 (D(x)-B)_+\le R(x):=\int_{2K}^x (D(t)-B)_+\,\frac{dt}{t}
                       \qquad(2K\le x\le T).
$$
Since $(R(x)/x)'\le0$ almost everywhere and $R(2K)=0$, absolute continuity gives $R=0$. Thus $q\ge w$ throughout, up to null sets. This proves (14). This includes $r=0$ for an atom of mass at least $B$.

**One downward crossing of the level $1/2$.** Suppose that for some $0\le s\le r$ we have $\chi\ge1/2$ on $(0,s)$ and $\chi\le1/2$ on $(s,r)$, up to null sets. Write
$$
 P(t)=F(t)L(t)-2\int_0^t u g(u)\,du .
$$
This function is absolutely continuous on $[0,r]$, with $P(0)=0$ even in the presence of an atom. We show $P'\ge0$ almost everywhere. By (2),
$$
 q(u)\ge u g(u)/F(u),\qquad 2u g(u)\ge F(u)\quad(0<u<s),
$$
where the first inequality holds throughout $(0,r)$. Thus $q=1$ up to $s$ and $P'=F-tg\ge0$ there. For $s<t<r$ set $x=s/t$ and $\alpha=F(t-s)/F(t)\ge1-x$. Splitting (2) at $t-s$ gives $2tg(t)\le(2-\alpha)F(t)$.

We claim $D(t)/t\le\alpha/(1+x)$. If $x\le1/2$, integrate $q(u)\ge u g(u)/F(u)$ from $t-s$ to $t$. This interval is disjoint from $(0,s)$ up to endpoints, so $L(t)\ge s+(t-s)(1-\alpha)$. Hence $D(t)/t\le(1-x)\alpha$ as required.

If $x>1/2$, put $v=F(s)/F(t)$. Integrating instead from $s$ to $t$ gives
$$
 D(t)/t\le 1-x-x(1-v)\le(1-x)v\le x\alpha .
$$
Here $v/s\le\alpha/(t-s)$ by monotonicity of $F(u)/u$. Also $2u g(u)\ge F(u)-F(u-s)$ for $s<u<t$ by (2), so $1-q(u)\le F(u-s)/F(u)\le\alpha/v$. As $v\ge x$, we have $D(t)/t\le(1-x)\alpha/x$. The lesser of $x$ and $(1-x)/x$ is at most $1/(1+x)$, according as $x+x^2\le1$ or $x+x^2\ge1$. This proves the claim.

Since $2-\alpha\le1+x$, the claim gives $(t+D(t))g(t)\le F(t)$. Where $q=1$ this gives $P'=F-(t+D)g\ge0$. Where $q=2g<1$ we have $P'=(2F+L-2t)g\ge0$. Thus $K\Delta=P(r)\ge0$. Take $r=T/2$ to obtain the sharp bound. This includes nonincreasing controls on the first half. Equality holds for $\chi=0$ and $h=1$.

**A shorter initial interval.** For $0<r\le T$, conditioning on the absence of jumps above $r$ and using the full process up to $r$ as a stochastic upper bound gives
$$
 K=e^\gamma T\exp\left(-\int_r^T\chi(y)\,\frac{dy}{y}\right)
      \Pr(S_r\le r)\ge T\exp\left(-\int_r^T\chi(y)\,\frac{dy}{y}\right).
$$
Thus the same condition on $(0,r)$ suffices whenever the last integral is at most $\log 2$.

For the example in Section 6 take $r=1$. The density on $(0,1]$ equals $K=20/7>T/2$, so $Y$ is uniform there and $\Delta=0$. As $b=1$ from $T-1$ to $5$ and vanishes on the final interval, the expectation in (14) is $(99/100)^2/2=9801/20000$. For $H=\int_0^T h(t)\,dt$ and $J=\int_0^T h(t)(1-g(t))\,dt$ we have $2J\le H+D(T)$. Since $B=5/2$, this yields
$$
 \frac{J}{B+H}\le\frac12-\frac{9801}{40000(B+T)}
   =\frac{140399}{300400}<\frac12 .
$$
The pointwise comparison fails here, but the integral comparison has a positive margin. No argument above supplies a cutoff satisfying (13) for every measurable control.

## 8. Controls between one fifth and four fifths

**Theorem.** Suppose $1/5\le\chi(t)\le4/5$ almost everywhere for $0<t<T/2$. There is no further restriction on the second half. Then, with $H,J$ as in Section 7,

$$
                 \frac{J}{B+H}<\frac{479}{960}.
$$

There is no bound on the number of crossings of the level $1/2$ in this hypothesis.

**Proof.** Take $r=T/2$, $K=F(r)$ and put $\alpha=K/r$. By (4) applied to the stopped process, and since $A_r\ge1$ in (5),

$$
             \alpha\ge \exp(B_r/(2r))\ge e^{1/10}>11/10 .
$$

For $0<x\le1$ write $f(x)=F(rx)/K$, $z(x)=xf'(x)/f(x)$. Put $\ell=1/5$, $v=4/5$. By (2), $z$ is an average of $\chi$ over an initial interval against a probability measure obtained from $\mu$. Thus $\ell\le z\le v$ almost everywhere. A null exceptional set in the control contributes nothing for almost every $x$, by Fubini. Integrating the logarithmic derivative from $x$ to 1 gives $f(x)\ge x^v$.

For fixed $x$ the function $u\mapsto\min(1,2\alpha f(x)u/x)$ is concave. It equals one at $u=v$. Its value at $\ell$ is at least $1-E(x)$, where

$$
              E(x)=\left(1-\frac{11}{25}x^{-1/5}\right)_+.
$$

The chord between these endpoints gives $q(rx)\ge1-E(x)(v-z(x))/(v-\ell)$. Integration by parts, using $xf(x)\to0$ at zero, yields

$$
       \int_0^1 (v-z)f\,dx=(1+v)\int_0^1 f\,dx-1 .
$$

Since $\Delta/r=\int_0^1(q(rx)-2xf'(x))\,dx$, it follows that

$$
\begin{aligned}
 \frac{\Delta}r
 &\ge\frac{1-v}{1+v}
       +\int_0^1(v-z)\left(\frac{2f}{1+v}-\frac{E}{v-\ell}\right)\,dx\\
 &\ge\frac19-\int_0^1
       \left(1-\frac{11}{25}x^{-1/5}-\frac23 x^{4/5}\right)_+\,dx .
\end{aligned}
$$

The last inequality uses $0\le v-z\le v-\ell$ and $f\ge x^v$. Under $x=t^5$ the loss integral becomes $\int_0^1 5t^3(\phi(t))_+\,dt$, where $\phi(t)=t-11/25-2t^5/3$. Take $a=9/20$, $c=19/20$. Direct rational evaluation gives

$$
 \phi'(a)>0>\phi'(c),\qquad -3/500<\phi(a),\phi(c)<0 .
$$

Concavity makes $\phi$ negative outside $[a,c]$ and greater than $-3/500$ inside. Thus the loss is at most

$$
 \int_a^c 5t^3(\phi(t)+3/500)\,dt
 =\left[t^5-\frac{217}{400}t^4-\frac{10}{27}t^9\right]_a^c
 <\frac19-\frac1{120}.
$$

Consequently $\Delta>r/120$. We have $2K\ge T$, so (14) gives $D(T)\le B-\Delta$. Finally $2J\le H+D(T)$ and $0<B+H\le2T$ give the stated bound.

## 9. A one-sided condition on the first half

**Theorem.** If $\chi\ge1/5$ almost everywhere on $(0,T/2)$, then $D(T)\le B$, hence $2J\le B+H$. The only other restriction is the original $0\le\chi\le1$. Section 8 proves the stronger numerical bound under its two-sided hypothesis.

**A truncated mass criterion.**
Let $R=T/2$ and take the first $R$ units of mass of $\mu$ in increasing order, taking only the required fraction of any atom at the cutoff. Divide by $R$ to obtain the law of $Y$. Thus $\Pr(Y\le y)=\min(1,F(y)/R)$ for $y\ge0$. Since $F(R)\ge R$, we have $Y\le R$. Extend $\chi$ by zero off its interval and set $w(t)=\mathbb E\chi(t-Y)$. By (2), $tg(t)\ge Rw(t)$, so $q(t)\ge w(t)$ almost everywhere up to $T$.

Whenever $0\le r\le T$ and $F(r)\ge R$, we have $Y\le r$. Integration from $r$ to $T$ gives

$$
 \begin{aligned}
 D(T)&\le D(r)+\mathbb E(B_{T-Y}-B_{r-Y})\\
     &=B+D(r)-\mathcal H(r)-\mathbb E\int_{T-Y}^T b(s)\,ds,\\
 \mathcal H(r)&=\int_0^r b(s)\min(1,F(r-s)/R)\,ds .
 \end{aligned} \tag{16}
$$

The last identity uses Fubini's theorem. We shall prove $D(R)\le\mathcal H(R)$.

**A lower bound for the density.**
Write $c=1/5$, $\delta=1-c$, $m=69/200$. For almost every $0<t<R$ we claim

$$
 G(t):=g(t)/A_t\ge m_c:=\exp((1-c)\gamma)/\Gamma(c)>m . \tag{17}
$$

Here $A_t$ is the multiplier in (5). With constant numerator $c$, (2) gives $xg(x)=cF(x)$ up to the stopping point $u$. Hence the normalized density there is $m_c(x/u)^{c-1}$ for $0<x\le u$. Indeed the Laplace transform in Section 1, with the exponent of the Poisson factor multiplied by $c$, is asymptotic to $e^{(1-c)\gamma}u^{1-c}s^{-c}$ as the transform variable $s$ tends to infinity. Integration of $x^{c-1}e^{-sx}$ determines the coefficient.

Write $\eta=\chi-c$ on $(0,R)$. First suppose $\eta$ vanishes on $(0,\varepsilon)$. Interpolate by $c+\theta\eta$, $0\le\theta\le1$, and denote the endpoint density stopped and normalized at $x$ by $G_\theta(x)$. Differentiating the Poisson series for the finite increment yields

$$
 \partial_\theta G_\theta(x)=
 \int_0^x\frac{\eta(s)}s
 \left[\exp\left(\int_{x-s}^x\frac{1-c-\theta\eta(v)}v\,dv\right)
 G_\theta(x-s)-G_\theta(x)\right]ds.
$$

The exponential changes the stopping point as in (5). For fixed $x$, the increment has bounded intensity density. Convolving its positive-point terms with the integrable constant-control density gives continuous functions. The series and its derivative converge uniformly there by the factorial denominators, since the $k$-fold intensity convolution is bounded by the supremum of the density times the $(k-1)$st power of the total intensity.

On $(0,\varepsilon]$ we have $G_\theta=m_c$. On successive intervals of length $\varepsilon$, the exponential is at least one and the earlier values are at least $m_c$. Thus $\partial_\theta G_\theta(x)\ge(m_c-G_\theta(x))\int_0^x\eta(s)\,ds/s$. An integrating factor and $G_0(x)=m_c$ give the assertion by induction. At every fixed stop $u\le R$, the density at $x<u$ is therefore at least $m_c\exp(\int_x^u b(v)\,dv/v)$ with the truncated control. As $\varepsilon$ decreases to zero, the laws converge weakly by the mean bound on the discarded jumps. Testing against nonnegative continuous functions of compact support in $(0,u)$ preserves the lower bound, which is eventually unchanged on the support. Taking $u=R$ and restoring the multiplier proves the first inequality in (17).

Euler's product gives $m_c=c\exp(\gamma-S)$ with $S=\sum_{j\ge1}(c/j-\log(1+c/j))$. Use the alternating expansion through degree four, $\zeta(2)<5/3$, $\zeta(3)\ge9/8$, $\zeta(4)\le4/3$ and $e^\gamma>1.78$ from the constant bounds. The upper estimates on the zeta values follow by the integral test after six and one terms, respectively. Thus

$$
 m_c>\frac{89}{250}\left(1-\frac{5/3}{50}+\frac{9/8}{375}-\frac{4/3}{2500}\right)>m.
$$

**Estimates up to $R$.**
At time $t$ write $r=B_t/t$, and put

$$
 M(r)=\max\left\{\sum_{i=0}^4\frac{(3r/5)^i}{i!},\quad
 Q(r)\right\},\qquad Q(r)=1+r-\tfrac45r^2-\tfrac{11}{50}r^3.
$$

In (4) replace the lower bound $1-\theta$ on the scaled logarithmic derivative by $1-\delta\theta$. Integration gives $F(t)/(tA_t)\ge\exp(3r/5)$. Section 4 also gives the bound $Q(r)$. We deduce

$$
 G(t)\ge\max\{m,\ cM(r)+m(\delta-r),\
 M(r)(1-\delta(r/\delta)^{1/5}),\ M(r)-3.485r\}. \tag{18}
$$

For the second bound split $\chi=c+(\chi-c)$ in (2), using $g(y)\ge mA_y\ge mA_t$ for $0<y<t$. For the third use (10a) with exponent $c$ and weight $b(t-y)/\delta$ on $(0,t)$. Its proof applies since $c\le yg(y)/F(y)\le1$ and there is no atom at zero. The fourth follows from (7) by scaling. Thus $q(t)=1$ almost everywhere where $r\le10/53$, since $Q(r)-3.485r$ decreases on that interval to a value above $1/2$.

Suppose $D(R)>0$, the other case being immediate by (16). Let $x$ be the essential supremum of the times below $R$ with $q(t)<1$. By continuity of $B_t$ and the preceding estimate, $B_x\ge10x/53>0$. Measure time and mass in units of $B_x$, so $B_x=1$. This scaling preserves the densities and scales both sides of the desired inequality equally. Now $5/4\le x\le53/10$ and $D(R)=D(x)$. Since $F(t)/t$ decreases weakly and $B_R\ge1$,

$$
 \mathcal H(R)\ge\int_0^x b(t) H_x(t)\,dt,\qquad
 H_x(t)=\min\{1,(1-t/x)(1+3/(5x))\}.
$$

Indeed $F(R-t)/R\ge(1-t/R)\exp(3/(5R))$. The quadratic $(1-tu)(1+3u/5)$ takes its minimum for $0\le u\le1/x$ at an endpoint.

**Integrating the deficit.**
Let $f(y)$ be the nonincreasing step function described below, with $0\le f\le31/100$, vanishing for $y\ge53/10$. On $y=t/B_t$ it majorizes $(1-2G(t))_+$ by (18). Put

$$
 \Phi(y)=\int_0^y f(v)\,dv,\quad P(y)=\Phi(y)-yf(y),
 \qquad W(t)=\left(1-\frac1{h_0}\int_t^x\frac{b(s)}s\,ds\right)_+,\quad h_0=9/20.
$$

Since $A_t\ge\exp(\int_t^x b(s)\,ds/s)$, $G\ge m$ and $31/(100h_0)<2m$, the bound $e^v\ge1+v$ gives $1-q(t)\le f(y)W(t)$. If $B_t=0$, the deficit is zero and we take $y=\infty$, with $P(\infty)=\Phi(53/10)$ and $\Phi(y)/y\to0$.

Let $\tau=\inf\{t>0: W(t)>0,\ t\le x\}$ and $Y_0=B_\tau$. Where $B_t>0$, the derivative of $B_t\Phi(t/B_t)$ is $f(y)+b(t)P(y)$ almost everywhere, including step boundaries since $y'=0$ almost everywhere on each level set. The primitive extends by zero on $B_t=0$ and is absolutely continuous there and across the transition, by boundedness of $\Phi,P,f$ and the derivative formula. Integration by parts gives

$$
 D(x)\le \Phi(x)-\int_\tau^x b(t)
     \left[W(t)P(y)+\frac{\Phi(y)}{yh_0}\right]dt. \tag{19}
$$

The boundary term at $\tau$ vanishes since either $W(\tau)=0$ or the primitive tends to zero. If $\tau>0$, putting the remaining mass $1-Y_0$ at density $\delta$ immediately after $\tau$ maximizes its integral against $1/t$. Hence

$$
 h_0\le\delta\log(1+(1-Y_0)/(\delta\tau)).
$$

Since $\delta(\exp(h_0/\delta)-1)>3/5$ already through the fourth Taylor term, in all cases

$$
 \tau\le\min\{5(1-Y_0)/3,\ x-(1-Y_0)/\delta\},\qquad
 Y_0\le\delta\tau\le4(1-Y_0)/3 .
$$

In particular $Y_0\le4/7$.

**A finite rational inequality.**
Use $X=B_t$ as variable in the integrals with measure $b(t)\,dt$. This gives Lebesgue measure on $[0,1]$. Take the nondecreasing generalized inverse $t=t(X)$, so $y=t/X$. It suffices by (19) to show

$$
 \int_0^1\left[H_x(t)+\mathbf1_{\{X>Y_0\}}
      \left(W(t)P(y)+\frac{\Phi(y)}{yh_0}\right)\right]dX
                  >\Phi(x)+7/1000 .\tag{20}
$$

We give all details of the enclosure used in `lower_control` in the supplied program.

Define $f$ on $[j/20,(j+1)/20)$ for $25\le j\le105$ by putting $u=20/(j+1)$, $v=20/j$. In $M$ use the Taylor sum at $u$ and $\min(Q(u),Q(v))$, valid by concavity of $Q$. In (18) replace $M$ by this lower bound and the remaining $r$ by $v$.
Round the fifth root upwards in units of $10^{-6}$ by integer powers. For the resulting lower bound $z$ round $(1-2z)_+$ upwards in units of $10^{-5}$. Take the maximum of this value and all those to its right. Use $31/100$ below $5/4$ and zero from $53/10$ onwards. This defines a right-continuous function with $\Phi(53/10)=1099261/10^6$.

For each $x\in[U,V]=[j/20,(j+1)/20]$ in this range, partition $X$ into 70 equal intervals $[a,b]$. We have $t\le t_{\max}=V-(1-b)/\delta$. On a cell following the one containing $Y_0$, use the following bounds.

- For $y$ in a mesh interval $[l,r]$ of length $1/20$ between $5/4$ and $53/10$, omit the interval if $la>t_{\max}$. Otherwise

$$
 H_x(t)\ge\min\{1,(1+3/(5V))\max(1-br/U,(1-b)/(\delta V))\}.
$$

The first term in the maximum uses $t\le br$, the second uses $x-t\ge(1-b)/\delta$. The remaining summand is bounded below by

$$
 P(l)\left(1-\frac{1-a}{lah_0}\right)_++\frac{\Phi(r)}{rh_0}.
$$

The first term is taken as zero at $a=0$. Indeed $P$ is nondecreasing, $\Phi(y)/y$ is nonincreasing, and $\int_t^x b(s)\,ds/s\le(1-X)/t$.
- For $y\ge53/10$ minimize the lower bound

$$
 K(t)+\Phi(53/10)\left(\frac a{th_0}+
          \left(1-\frac{1-a}{th_0}\right)_+\right),\quad
 K(t)=\min\{1,(1-t/U)(1+3/(5V))\},
$$

on $[53a/10,t_{\max}]$ if nonempty. At $t=0$ take the parenthesis as zero. Test the endpoints and the point $(1-a)/h_0$ when present. Below that point the bound is nonincreasing. Above it the bound is concave for $a\le1/2$ and nonincreasing for $a>1/2$. This proves sufficiency of the three tests.

Take the least applicable lower bound in each such cell. For $Y_0\in[A,B']=[i/70,(i+1)/70]$, $0\le i<40$, discard cell $i$ by nonnegativity. On earlier cells take $K(t_*)$ with

$$
 t_*=\min\{5(1-A)/3,\ V-(1-B')/\delta\}-(A-b)/\delta.
$$

Indeed $t\le\tau-(Y_0-X)/\delta\le t_*$. Average the bounds with weight $1/70$ and subtract $\Phi(V)$. Among all $81\cdot40=3240$ cases the least difference occurs at $(j,i)=(100,39)$ and exceeds $7/1000$. This proves (20), and then (16) proves the theorem. $\square$

## 10. Numerical details and scope

Run `python verify227.py` with Python 3.11 or later. The script uses exact fractions. It checks the constants, the inequalities on all 7,720 rectangles, the area under the step function, the density and integral bounds for the example, the rational estimates in Section 8 and the 3,240 cases of (20). For the constant bounds it takes $n=4096$ and encloses $H_n-\log n-\gamma$ between $1/(2(n+1))$ and $1/(2n)$. Indeed, integrate $1/x-1/(j+1)$ from $j$ to $j+1$ and sum from $j=n$ to infinity, bounding the denominator $x(j+1)$ above and below. The lower sum dominates the integral of $1/(2x^2)$ from $n+1$ onward. The script encloses $\log2$ by the positive series for $2\operatorname{arctanh}(1/3)$ with a geometric tail, and the exponential on $[0,1]$ by a Taylor polynomial and twice the next term.

For the arithmetic motivation see [Hildebrand](https://matwbn.icm.edu.pl/ksiazki/aa/aa48/aa4831.pdf#page=26) and the [model of Granville and Soundararajan](https://www.impan.pl/shop/publication/transaction/download/product/83116). The estimates concern the positive functional. Its unrestricted optimum and the absolute deviation are separate questions.
