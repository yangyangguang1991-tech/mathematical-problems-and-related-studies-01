# The critical window and binary optimization

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-170](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-170) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

Take $L$ consecutive starting points in the [two-state recursion](manuscript.pdf), all driven by the same uniform ternary digits. Put $X=\log L\to\infty$, $a=\log(3/2)$, $\lambda=\log3$, $p=2/9$ and

$$
 K=2\lceil X/\log(9/8)\rceil.
$$

Let $D_{\min}$ and $D_{\max}$ be the smallest and largest counts of extra steps after $K$ rounds. We prove

$$
 \frac{D_{\min}-pK}{X}\xrightarrow{\Pr}-p/a,\qquad
 \Pr\left(0.96697<\frac{D_{\max}-D_{\min}}X<1.504\right)\to1 .           \tag{1}
$$

The lower endpoint uses the [stopping certificate](stop.md). The same statements hold for a uniform integer start in $[1,N]$ when $3^K=o(N)$, by discarding the first and last incomplete blocks. Section 4 gives a sufficient condition for a unique critical curve. We leave that condition open.

## 1. The first crossing

For each path put $F_j=L(2/3)^j2^{D_j}$ and $\tau=\min\{j:F_j\le1\}$. Since extra costs cannot occur in consecutive rounds, $X/a\le\tau\le K$. At the crossing,

$$
 2/3<F_\tau\le1,\qquad D_\tau=(a\tau-X)/\log2+O(1).                     \tag{2}
$$

Given $\tau=j$, there is at most one possible count, because the permitted half-open interval has length $a/\log2<1$. For fixed first $j$ digits the rounding bound of 14 gives endpoint differences at most 29 among these paths. Hence at most 60 distinct representatives remain for this crossing time. Conditionally on that prefix, each representative has independent uniform future digits on its own path. The martingale $3D_r-P_r-2r/3$ has jumps bounded by two. Summing its exponential tail over the representatives and then the $O(X)$ possible times gives

$$
 \max_{\text{paths}}|D_K-D_\tau-p(K-\tau)|=O_{\Pr}(\sqrt{X\log X}).        \tag{3}
$$

The same argument applies simultaneously at any specified times and counts with $F_j=O(1)$, provided the list has polynomial size in $X$. It allows later selection of a path using digits beyond the prefix.

The coefficient $a/\log2-p$ is positive, so (2) and (3) give the lower bound for $D_{\min}$. For the matching upper bound take $j=\lfloor\log_{3/2}(L/2)\rfloor$, $R=(3/2)^j$ and $m=\lceil n/R\rceil$. The white image $U^j(m)$ belongs to $[n,n+L)$ since $Rm\le U^j(m)<R(m+1)\le n+2R$. Its first $j$ rounds have zero extra cost and $F_j\le3$. Use (3) in its specified-count version. For this argument take the representative $n\in[3^K,2\cdot3^K)$ of the input residue to stay above the root.

For the largest crossing time, at $j=\lceil6.61X\rceil$ a union bound using the moment $\mathbb E 9^{D_j}$ gives

$$
 \Pr(\exists i:F_{i,j}>1)
 \ll\exp\left(X+j\log((3+\sqrt{73})/6)-\frac{aj-X}{\log2}\log9\right)=o(1).
$$

See [Section 6 of the interval paper](related-178.pdf) and the [rational check](../rechecks/potential.py). Thus (2) and (3) give the upper bound in (1), since $(a/\log2-p)(6.61-1/a)<1.5031$.

## 2. A binary optimization problem

Invert the endpoint transitions. Let N denote a singleton and P a pair, with upper endpoint $z$. A black round costs two operations. All other rounds cost one.

| Start | Condition | End | Cost | Black rounds |
|---|---|---|---:|---:|
| N | Any | N at $\lceil3z/2\rceil$ | 1 | 0 |
| N | Any | P at $\lfloor3z/2\rfloor+1$ | 1 | 0 |
| P | $2\mid z$ | P at $3z/2$ | 1 | 0 |
| P | $z\equiv2\pmod4$ | N at $(3z-2)/4$ | 2 | 1 |

Let $M_T(y)$ be the largest number of black rounds in an admissible word of cost exactly $T$ from a singleton at $y$ to a singleton. Use the affine rules on arbitrary integer representatives. Each black round requires a prior entry into P, so $0\le M_T\le T/3$. Every count between zero and the maximum is possible. Stop at the last required black round and fill the remaining budget by white singleton steps.

Feasibility depends only on $y\bmod2^T$. For a word with $d$ black rounds, replacing $y$ by $y+2^T s$ adds $3^{T-d}s$ to its output. Under independent uniform input bits, choose a maximizing word with a fixed tie rule using only the first $T$ bits. Conditionally on those bits, the output has uniform residues modulo every power of two because its remaining multiplier is odd. Thus $m_T=\mathbb E M_T$ is superadditive, and

$$
                    \alpha=\lim_T m_T/T=\sup_T m_T/T.
$$

For $\rho<\alpha$, choose a fixed $b$ with $m_b/b>\rho$. Concatenate optimal words of cost $b$ and fill the final remainder with white steps. The block rewards are independent, identically distributed and bounded, so the exponential inequality for their sum gives

$$
                 \Pr(M_T<\rho T)\le C_\rho e^{-c_\rho T}.                  \tag{4}
$$

Together with convergence of the means and boundedness, this gives $M_T/T\to\alpha$ in mean. Indeed the negative part of $M_T/T-\alpha$ tends to zero in mean by (4), and the positive part then does too.

## 3. Returning to a ternary window

The function $G(\rho)=((1+p)\rho-p)/(a-\lambda\rho)$ is strictly increasing on $[0,1/3]$ with positive denominator. For every $0<\rho<\alpha$,

$$
                  D_{\max}\ge pK+G(\rho)X-o_{\Pr}(X).                    \tag{5}
$$

Take
$$
 T=\left\lfloor\frac{X-\log64-\lambda}{a-\lambda\rho}\right\rfloor,\quad
 d=\lfloor\rho T\rfloor,\quad j=T-d,\quad R=3^j/2^T.
$$

Then $R=\exp(aT-\lambda d)\asymp L$ and $R\le L/64$. Also $j\le K$ for large $L$, since $(1-\rho)/(a-\lambda\rho)$ increases to $2/\log(9/8)$ at $1/3$. For $n$ uniform in $[3^K,2\cdot3^K)$ take $y=\lfloor(n+L/2)/R\rfloor$. Translating $n$ by $3^j$ translates $y$ by $2^T$. Each residue modulo $2^T$ has at most $\lceil R\rceil$ preimages per period of length $3^j$, hence mass at most twice the uniform mass. Equation (4) gives, with probability tending to one, a word starting at $y$ of cost $T$ with exactly $d$ black rounds.

Write $x$ for its endpoint. Reversing the word gives $|y-x/R|\le14$, so $|x-(n+L/2)|\le15R<L/2$. Thus $x$ lies in the window and $D_j(x)=d$, $F_j=L/R=O(1)$. Use the simultaneous bound following (3) to obtain $D_K(x)=d+p(K-j)+o_{\Pr}(X)$. Substitution of $d-pj=G(\rho)X+O(1)$ proves (5). The calculation in [the stopping argument](stop.md) now gives the lower bound in (1).

## 4. A sufficient right-tail condition

Suppose that for every $\rho>\alpha$ one had

$$
                          \Pr(M_T\ge\rho T)=o(1/T).                       \tag{6}
$$

Then $(D_{\max}-D_{\min})/X$ would converge in probability to $G(\alpha)+p/a$. To see this, at a first crossing time $j$ let $d=D_j$ and $T=j+d$. Equation (2) gives $aT-\lambda d=X+O(1)$ and $T\asymp X$. Also $d/T\le1/3+O(1/T)$ because black rounds are nonconsecutive. By (3), an excess $D_{\max}>pK+(G(\alpha)+\epsilon)X$ would require some crossing with $d/T\ge\rho'>\alpha$, apart from probability $o(1)$.

For $R=3^j/2^T$ the possible upper endpoints are $A=\lfloor n/R\rfloor+i$ with $|i|\le17$, since $L/R\le1$. Each has mass modulo $2^T$ at most twice uniform. If the state is N, reversing the word gives $M_T(A)\ge d$. Sum (6) over $O(X)$ possible times.

If the state is P, continue $s\ge1$ rounds until reaching N. These rounds have zero extra cost and require $3^{s-1}\mid A$ but $3^s\nmid A$. For sampling use a whole period of length $3^{K+\lceil X\rceil}$ starting with a positive high part, which preserves the uniform prefix. For $s\le X$ the mass of each residue of $A$ modulo $3^s2^T$ is at most twice uniform by translation by $3^{j+s}$. There are two permissible residues modulo $3^s$. Within each, an increase of $3^s$ in $A$ adds $2^s$ to the new singleton $y'$. Thus the joint probability of this delay and $M_{T+s}(y')\ge d$ is at most

$$
                        4(2/3)^s\Pr_{\rm uniform}(M_{T+s}\ge d).
$$

For $s\le\eta X$ with $\eta$ sufficiently small we still have $d/(T+s)\ge\rho>\alpha$, so (6) and geometric summation suffice. Longer delays require $3^{\lfloor\eta X\rfloor}\mid A$, at exponentially small cost. This proves the conditional assertion.

In fact it suffices for each $\rho>\alpha$ that the sum of these upper-tail probabilities over $cX\le T\le CX$ tend to zero for every fixed $0<c<C$. For the singleton term, the crossing count is nondecreasing as a function of the candidate crossing time, by the unique integer in (2). Thus $j\mapsto T$ is injective, and so is $j\mapsto T+s$ for each fixed $s$. The same summation works with the geometric weights above. This weaker hypothesis also remains unproved.
