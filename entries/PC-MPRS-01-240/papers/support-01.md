# A direct proof of Daly's inequality (3.6)

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-240](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-240) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

[Theorem 3.2 of Daly](https://alea.impa.br/articles/v23/23-26.pdf#page=7) assumes infinitely divisible mixing distributions. The mixing variable in [equation (3.5)](https://alea.impa.br/articles/v23/23-26.pdf#page=9) is bounded and has positive variance when $n\ge2$. A representation as the sum of $m$ independent identically distributed variables would give each support diameter at most the original diameter divided by $m$, making the total variance tend to zero. We give a direct argument for [(3.6), p. 672](https://alea.impa.br/articles/v23/23-26.pdf#page=10) that retains the Stein factor.

## 1. Notation and result

Write $\lambda>0$ for Daly's $c$. Let $B_i$ be independent Bernoulli indicators with means $1/i$, put $X=\sum_{i=1}^n i B_i/n$ and let $D$ have the standard Dickman law. Conditional on $X$ and $D$, respectively, let $W$ and $Z$ be Poisson with means $\lambda X$ and $\lambda D$. Let $I$ be independent of the indicators and uniform on $\{1,\ldots,n\}$. Write $R=(1-B_I)I/n$, take $U$ uniform on $[0,1]$ and put $V=\lambda U$.

We use total variation defined by the supremum over events and the Wasserstein distance defined by 1-Lipschitz functions. In the notation of [Daly, equations (2.2)](https://alea.impa.br/articles/v23/23-26.pdf#page=3) to [(2.4)](https://alea.impa.br/articles/v23/23-26.pdf#page=4), let $M=M_1^{(Z)}(\mathcal H_{\rm TV})=\sup_A\|\Delta f_A\|_\infty$, where $\Delta f_A(k)=f_A(k+1)-f_A(k)$ and $f_A$ solves the Stein equation below for $h=\mathbf1_A$, with $f_A(0)=0$. We prove

$$
d_{\rm TV}(W,Z)
 \le \frac{\lambda^2}{2n}\frac{1+e^{-\lambda}}2
 \le \frac{\lambda^2}{2n}M
 \le \lambda^2 M\,d_W(R,U)
 =\lambda M\,d_W(\lambda R,V).
 \tag{A}
$$

The final two expressions are those in (3.6). The last inequality uses $ER=(n-1)/(2n)$ and $EU=1/2$, and the equality uses homogeneity. We allow dependence between $W$ and $R$.

## 2. The Stein factor

Write $p_j=\Pr(Z=j)$ and $\Phi(t)=E[t^Z]$. The Dickman Laplace transform gives

$$
\Phi(t)=\exp\left\{\int_0^1 (e^{\lambda(t-1)u}-1)\frac{du}{u}\right\},\qquad
 \frac{\Phi'(t)}{\Phi(t)}=\sum_{i\ge1}a_i t^{i-1},
 \quad a_i=\Pr({\rm Pois}(\lambda)\ge i).
$$

Indeed expand $\lambda\int_0^1e^{\lambda(t-1)u}\,du$. In particular $\sum a_i=\lambda$ and $a_1=p_1/p_0=1-e^{-\lambda}$. The Stein equation becomes

$$
\sum_{i\ge1} a_i f(k+i)-k f(k)=h(k)-Eh(Z).
$$

For bounded $h$ there is exactly one bounded solution normalized by $f(0)=0$. Choose an integer $K>\lambda$ and divide by $k$ for $k\ge K$. The resulting fixed point map on bounded sequences has contraction factor at most $\lambda/K$. Continue backwards to $k=1$. The recurrence $jp_j=\sum_{i=1}^j a_i p_{j-i}$ makes the expectation of the left side at $Z$ zero. Since $p_0>0$, the equation also holds at zero. Any solution with bounded first difference has at most linear growth and hence is bounded by the equation itself, since $\sum i a_i<\infty$.

For $h(k)=\mathbf1_{\{k=1\}}$ the solution at $k\ge1$ is

$$
f(k)=p_1\int_0^1\frac{t^{k-1}}{\Phi(t)}\,dt-1_{\{k=1\}}.
$$

Substitution gives the integral contribution $-p_1\int_0^1(t^k/\Phi(t))'\,dt=-p_1$. The integrand in the solution is bounded by $1/p_0$. Thus

$$
M\ge f(2)-f(1)=1-p_1\int_0^1\frac{1-t}{\Phi(t)}\,dt
 \ge 1-\frac{p_1}{2p_0}=\frac{1+e^{-\lambda}}2.
$$

## 3. The variance gap and Poisson smoothing

Take a Poisson point process of intensity $dt/t$ on $(0,1]$ and let $D$ be the sum of its points. The preceding Laplace transform identifies its law. Let $S_i$ be the sum of the points in $((i-1)/n,i/n]$ and $B_i$ its occupancy indicator. Disjoint cells give independence and the probability of an empty cell is $(i-1)/i$, including zero for the first cell. This is the coupling of [Arratia, Barbour and Tavaré, equations (6.2)](https://www.columbia.edu/cu/simontavare/STpapers-pdf/ABT06.pdf#page=14) and [(6.3)](https://www.columbia.edu/cu/simontavare/STpapers-pdf/ABT06.pdf#page=15). Since $ES_i=1/n$ and an empty cell contributes zero, $X_i=E[S_i\mid B_i]=iB_i/n$ and $X=E[D\mid B_1,\ldots,B_n]$. Also

$$
\operatorname{Var}(S_i)-\operatorname{Var}(X_i)
 =\int_{(i-1)/n}^{i/n} t\,dt-\frac{i-1}{n^2}=\frac1{2n^2}.
$$

Conditional Jensen gives $C(t)=E(t-D)_+-E(t-X)_+\ge0$. Equal means allow us to write $C(t)=E(D-t)_+-E(X-t)_+$, so its integral on the positive half-line is $(ED^2-EX^2)/2=1/(4n)$. Give $Q$ density $4nC(t)$ on this half-line. If $g$ has a bounded continuous second derivative, then

$$
E g(D)-E g(X)=\int_0^\infty g''(t) C(t)\,dt=\frac1{4n}E g''(Q).
$$

Taylor's integral remainder gives this identity by Fubini, using the finite second moments. Put $q_j(y)=e^{-y}y^j/j!$ for $j\ge0$, zero for negative indices, and define

$$
r(y)=\tfrac14\sum_{j\ge0}|q_j(y)-2q_{j-1}(y)+q_{j-2}(y)|.
$$

For an event $A$ take $g(t)=\sum_{j\in A}q_j(\lambda t)$. Second differences sum to zero, so $|g''(t)|\le2\lambda^2 r(\lambda t)$. When $0\le y\le1$, monotonicity of the probabilities from index zero gives $r(y)\le\tfrac12\sum|q_j-q_{j-1}|=e^{-y}$. For $y\ge1$ convolution with the Poisson law of mean $y-1$ gives $r(y)\le r(1)$. At 1 the second difference is $(j^2-3j+1)q_j(1)$, negative only for $j=1,2$. Hence $r(1)=3/(4e)<3/10$.

Take $a=7/10$. For $\lambda t\le1$, monotonicity and concavity give $1-r(\lambda t)\ge(1-e^{-\lambda})\min(t,1)$. For $\lambda t\ge1$ we have $1-r(\lambda t)>a$. Combining yields

$$
d_{\rm TV}(W,Z)\le\frac{\lambda^2}{2n}\big[1-(1-e^{-\lambda})E\min(Q,a)\big].
$$

## 4. A uniform truncated moment

Let $C_i(t)=E(t-S_i)_+-E(t-X_i)_+$ and give $Q_i$ density $4n^2C_i(t)$ on the positive half-line. In replacing $X_i$ by $S_i$ successively, the remaining sum $R_i=\sum_{j<i}S_j+\sum_{j>i}X_j$ is independent of the current cell. The telescoping identity $C(t)=\sum_i E C_i(t-R_i)$ makes the law of $Q$ the uniform mixture of the laws of $R_i+Q_i$, with $Q_i$ independent of $R_i$.

By monotonicity and conditional Jensen for concave truncation,
$E\min(R_i+Q_i,a)\ge E\min(R_i,a)\ge E\min(D-S_i,a)\ge E\min(D,a)-1/n$. The density of $D$ on $(0,1)$ is $d=e^{-\gamma}$. Thus for $n\ge17$,

$$
E\min(Q,a)\ge a-da^2/2-1/n \ge 27383/54400>1/2.
$$

Here $d<9/16$. The trapezoidal inequality for $1/x$ gives $\gamma>H_8-\log 8-1/16$ and $\sum_{j=0}^9(H_8-1/16)^j/j!>128/9$.

For $1\le n\le16$ put $b_j=n\Pr(nX=j)=[z^j]z\prod_{i=2}^n(1+z^i/(i-1))$. Since $0\le a-t\le1$ on $[0,a]$ and $C\ge0$,

$$
\begin{aligned}
 E\min(Q,a)&=a-4n\int_0^a(a-t)C(t)\,dt\\
 &\ge a-4n\int_0^a C(t)\,dt\\
 &=a-2nd a^3/3+2\sum_{j=1}^n b_j(a-j/n)_+^2.
 \end{aligned}
$$

Replacing $d$ with $9/16$ yields sixteen rational lower bounds whose minimum is $2091/4000$ at $n=2$. From the entry directory run `python -B support/set-01/verify_36.py` to reproduce the calculation. Thus $E\min(Q,a)>1/2$ for all $n$, proving (A). For each fixed $n$ the probability difference on the event $\{1\}$ is $\lambda^2/(2n)+O_n(\lambda^3)$ by Taylor expansion and the finite third moments. The leading coefficient in (A) is therefore sharp at zero.

## 5. An analytic check for small samples

Retaining $a-t$ in the integral gives

$$
E\min(Q,a)=a-nd a^4/6+\tfrac23\sum_{j=1}^n b_j(a-j/n)_+^3.
$$

For $n\le8$, discarding the nonnegative sum gives $E\min(Q,a)\ge a-8(9/16)a^4/6=0.519925$. For $9\le n\le16$ retain just $b_1=1$. The lower bound $F(n)=a-9na^4/96+(2/3)(a-1/n)^3$ satisfies $F'(x)\le-9a^4/96+2a^2/81<0$ on this interval, with $F(16)=0.51257265625$.
