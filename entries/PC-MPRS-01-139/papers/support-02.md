# The one-jump lower envelope and its attainment

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-139](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-139) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

## 1. Statement

Let $\chi:(0,1)\to[0,1]$ be measurable with finite logarithmic mass

$$
I=\int_0^1 \chi(s)\,\frac{ds}{s}>0.
$$

Take the sum $X$ of the points of a Poisson process with intensity $\chi(s)\,ds/s$. With $\gamma$ denoting Euler's constant, write

$$
\mu=e^\gamma\,\mathrm{Law}(X)=m\delta_0+g(t)\,dt,\qquad m=e^{\gamma-I}.
$$

Use the density only on $(0,1)$ in the following definition. Essential infima are with respect to Lebesgue measure.

$$
R(\chi)=\operatorname*{ess\,inf}_{0<t<1,\ \chi(t)>0}\frac{g(t)}{\chi(t)}.
$$

**Theorem.** The infimum of $R(\chi)$ over controls of given mass $I$ is exactly $e^{\gamma-I}$. An attaining control exists if and only if $0<I<1$. In this range one may take an indicator of a finite union of open intervals. The statement about attainment concerns the essential infimum, not evaluation at an individual point.

It follows that $2g\ge\chi$ almost everywhere for every control of mass $I$ if and only if $I\le\gamma+\log 2$. In that range,

$$
\int_0^1\min(1,2g(t))\,dt\ge\int_0^1\chi(t)\,dt.
$$

This proves the half bound in the variational model with this restriction on the inner control. If $I=0$, the pointwise and integral inequalities are automatic. The ratio on an empty support is not needed. For larger $I$ the pointwise estimate can fail. This does not disprove the integral inequality. The unrestricted optimal positive constant in [PC-MPRS-01-227](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-227) remains undetermined.

## 2. The best possible uniform lower bound

Set $f(s)=\chi(s)/s$ on $(0,1)$ and zero elsewhere. Conditioning on the number of points gives

$$
g(t)=m\sum_{j\ge1}\frac{f^{*j}(t)}{j!}.
$$

The series converges in $L^1$ by positivity and $\|f\|_1=I$. In particular $g(t)\ge m\chi(t)/t$. Also $t g(t)=\int\chi(t-u)\,d\mu(u)$ for almost every positive $t$, by symmetry among the $j$ summands in each convolution. Extend $\chi$ by zero outside $(0,1)$.

Fix $I$ and take $\delta>0$ sufficiently small. Put $L=-\log(1-\delta^2)$, so $0<L<I$. Choose the indicator of

$$
(\delta e^{-(I-L)},\delta)\ \cup\ (1-\delta^2,1).
$$

Its logarithmic mass is exactly $I$. On the last interval the contribution from samples containing a large point is exactly $m/t$, since the lower cutoff of the small interval exceeds $\delta^2$ when $\delta<e^{-I}$ and two large points already exceed 1. For samples with only small points, use the same convolution identity with only the small intensity. If $Y$ is the sum of small points, the remaining density is at most

$$
\frac{e^\gamma}{t}\Pr(Y\ge t-\delta)
 \le\frac{e^\gamma\delta}{t(t-\delta)},
$$

since $\mathbb E Y\le\delta$. The probability of having no large point is at most 1. The upper bound for the ratio on this positive-length interval tends to $m$. This proves sharpness over all controls.

## 3. Attainment below one

For $I<1$ take $n$ large enough that $n\log(1+1/n)>I$. Consider the open set

$$
A_n=\bigcup_{j=1}^n\left(\frac{j}{n+1},\frac{j}{n}\right).
$$

A sum with total index $J$ lies in $(J/(n+1),J/n)$, so obtaining 1 would require the impossible condition $n<J<n+1$. Intersect it with $(c,1)$, choosing $c$ to obtain exactly the required mass by continuity. The resulting indicator is one on a left neighborhood of 1 and has support bounded away from zero.

Here $f$ is bounded and integrable. For every $j\ge2$, $f^{*j}$ is continuous and vanishes at 1 because there is no representation. Only finitely many terms are relevant on a bounded neighborhood of 1. Consequently $g(t)/\chi(t)$ tends to $m$ in the essential sense from the left. The one-jump bound now proves attainment.

## 4. Which controls attain the bound?

Let $D$ be the union over positive integers $q$ of the density-one points in $(0,1)$ of the sets $\{\chi\ge1/q\}$. Up to a null set, $D$ is $\{\chi>0\}$ by the density theorem. Its logarithmic mass is at least $I$.

**Obstruction.** Suppose $1=x_1+\cdots+x_k$ with $x_i\in D$ and $k\ge2$. Choose a common $q$ so each $x_i$ has density one in $B=\{\chi\ge1/q\}$. The continuous convolution $\mathbf1_B*\mathbf1_B$ is positive at $x_1+x_2$. Indeed, the two relevant sets each occupy more than half a sufficiently small symmetric interval around $x_1$. Successive convolution with $\mathbf1_B$ retains strict positivity at the successive partial sums, since the next density point has positive measure of $B$ in every neighborhood. Thus $\mathbf1_B^{*k}$ has a positive lower bound on a neighborhood of 1. Since $f\ge\mathbf1_B/q$, the $k$-jump term supplies a positive lower bound there in addition to the one-jump term. Dividing it by $0<\chi(t)\le1$ preserves this lower bound. Away from that neighborhood $m/t$ itself stays strictly above $m$ by a uniform margin. Thus $R(\chi)>m$.

**A converse for controls with a nonvanishing upper tail.** If for some $q$ the set $\{\chi\ge1/q\}$ has positive measure in every left neighborhood of 1, then $R(\chi)=m$ exactly when $D$ avoids 1 as a finite sum. Indeed, under avoidance, $D$ is bounded away from zero, as shown below. Set $f=0$ off $D$ up to a null modification. Then $f$ is bounded and integrable. All higher convolutions are continuous and vanish at 1, and only finitely many matter there. On the indicated level set division by $\chi$ costs at most $q$, giving the converse. In particular an indicator attains the bound precisely if its essential supremum of occupied locations is 1 and its density points avoid the sum 1. Necessity of the endpoint condition follows from $g/\chi\ge m/t$.

The qualification on the tail matters. Take $\chi=1$ on $(2/5,1/2)$, $\chi(t)=(1-t)^p$ on $(9/10,1)$ with $p>0$, and zero elsewhere. The density points avoid 1. At $t=1-y$ for small $y>0$ only the two small jumps can augment the one-jump term. Their convolution is
$$
 \int_{1/2-y}^{1/2}\frac{ds}{s(1-y-s)}\sim4y.
$$
Thus $g(t)/\chi(t)=m/t+(2m+o(1))y^{1-p}$. The lower envelope equals $m$ exactly for $p<1$. For $p\ge1$ the gap is positive near 1 and the one-jump bound suffices elsewhere.

## 5. A strict mass estimate for the obstruction

Here are the details that force a representation when $I\ge1$. Suppose $D$ avoids 1. If $D$ accumulates at zero then $D\cap(0,1/2)$ has positive measure, by its construction from density points. The sum of this part with itself contains an interval $(u,v)\subset(0,1)$ by continuity and positive integral of the convolution of its indicator with itself. Taking $y\in D$ with $0<y<v-u$ gives $1-ky\in(u,v)$ for $k=\lfloor(1-v)/y\rfloor+1$, a contradiction. Choose $0<a<\inf D$.

For a compact $K\subset D$, each sumset $jK$ with $1\le j\le1/a$ is compact and misses 1. A sufficiently small open neighborhood of $K$ inside $(a,1)$ avoids all these representations by positive distance. Larger sums exceed 1. Cover $K$ there by finitely many open intervals. It suffices to prove for every such admissible finite union $T$ that
$$
 \int_T\frac{dx}{x}\le1-a+\log(1+a)<1.
$$
Inner regularity then gives $I<1$.

Fix the possible right endpoints of the components of $T$ and maximize logarithmic mass among admissible disjoint intervals using any subset of that list, allowing their left endpoints to range freely in $(0,1)$. For right endpoint $b$ the left endpoint is at least $1/(\lfloor1/b\rfloor+1)$ by repetitions. Compactness gives a maximum after dropping collapses, since any representation by interior points persists under small perturbations. Touching intervals may be merged. To see this, perturb a putative new sum of $k\ge2$ terms by adding a small common increment to the first $k-1$ and subtracting their total increment from the last. Avoid the finitely many increments hitting the filled point. This contradicts avoidance before merging.

Order the remaining intervals $(u_i,b_i)$ increasingly with strict gaps, put $b_0=0$, $d_i=b_i-b_{i-1}$ and $r_i=b_i/u_i-1$. For nonzero nonnegative integer rows $h$ the constraints are $h\cdot u\ge1$ whenever $h\cdot b>1$. Locally only finitely many matter since all $u_i$ are positive. On a contact $h\cdot u=1$, replace one copy of interval $i$ by the preceding one, deleting it if $i=1$. The lower sum decreases, so the new upper sum is at most 1. Hence $w=h\cdot(b-u)\le d_i$ whenever $h_i>0$. The direction
$$
 v_i=u_i\big(\log(1+d_i)-\log(1+r_i)\big)
$$
satisfies $h\cdot v\ge0$ on all contacts by Jensen's inequality with weights $h_i u_i$, whose average of $r_i$ is $w$. Thus small positive steps are feasible. The derivative $-\sum v_i/u_i$ is nonpositive. The maximum mass is therefore at most $\sum\log(1+d_i)$. Since $d_1=b_1>a$ even if the maximization moved the left endpoints, and $\sum d_i\le1$, this proves the desired strict bound.

## 6. Threshold, scaling and sources

The pointwise threshold now follows from the exact infimum, including its endpoint. With controls supported in $(0,b)$ in place of $(0,1)$ the infimum of the ratio is $m/b$ by scaling. The threshold becomes $I\le\gamma+\log(2/b)$ for the same factor two, and the integral inequality holds on $(0,b)$ whenever this condition holds. The range of attainment of the infimum is unchanged.

The strictness assertion is credited to Bleichenbacher in the [West Coast Number Theory report](https://westcoastnumbertheory.org/wp-content/uploads/2018/02/wcnt-problems-2002.pdf#page=4). Section 5 adapts the endpoint argument of [Lenstra and Pomerance, Section 9](https://math.dartmouth.edu/~carlp/aksfinal.pdf#page=31). The Poisson series is the elementary compound Poisson expansion. The unrestricted integral optimization is discussed in [PC-MPRS-01-227](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-227).
