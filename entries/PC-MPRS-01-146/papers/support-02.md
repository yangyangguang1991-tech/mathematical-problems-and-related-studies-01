# Complementary pairs and stability

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-146](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-146) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

## 1. The value and all maximizers

Call a set admissible if no nonempty finite sum of its elements is one. Summands may repeat. For $1/3\le a<t\le1$, let $M_{\max}(a,t)$ be the supremum of $M(S)=\int_S dx/x$ over admissible measurable $S\subseteq[a,t)$. Then
$$
 C(a)=\sup_{a<t\le1}\frac{M_{\max}(a,t)}t=
 \begin{cases}
 \log(1/(2a(1-a))),&1/3\le a<1/2,\\
 \log(1/a),&1/2\le a<1 .
 \end{cases}
$$
For $a\ge1/2$ the unique optimum has $t=1$ and $S=(a,1)$. For $1/3\le a<1/2$ the optimum has $t=1$ and $S=(a,1/2)\cup(1-a,1)$. At $a=1/3$ there is one additional optimum, with $t=1/2$ and $S=(1/3,1/2)$. Throughout, sets are identified up to null sets within the admissible class. An arbitrary null modification may introduce a forbidden sum.

**Proof.** When $a\ge1/2$ one may fill $(a,t)$, with mass $\log(t/a)$. The derivative of its ratio is $(1-\log(t/a))/t^2>0$ since $\log2<1$.

For $1/3\le a<1/2$, a sum of three terms equal to one could only consist of three copies of $1/3$. Longer sums are impossible. Exclude $1/3$ and $1/2$ when present. On each remaining pair $\{v,1-v\}$ with $v<1/2$ at most one member may be selected. Reflection preserves measure and $1/v>1/(1-v)$, so choose the lower member whenever it is available, filling every allowed unpaired part. This choice is unique up to null sets. With $A=\log(1/(2a))$ it gives
$$
 M_{\max}(a,t)=\begin{cases}
 \log(t/a),&a<t\le1/2,\\
 A,&1/2\le t\le1-a,\\
 A+\log(t/(1-a)),&1-a\le t\le1 .
 \end{cases}
$$
The respective realizing sets $S_*(a,t)$ are $(a,t)$, $(a,1/2)$ and $(a,1/2)\cup(1-a,t)$. The largest mass is at most $\log(9/4)<1$. The ratio therefore has positive derivative $(1-M_{\max})/t^2$ on the first and last pieces, and is strictly decreasing on the middle piece. Its value at one exceeds its value at one half by $\log(2a/(1-a))\ge0$, with equality only at $a=1/3$.

## 2. Quantitative stability at each upper endpoint

For any allowed $a,t$, use $S_*=(a,t)$ for $a\ge1/2$ and the sets above otherwise. Put $\delta=|S\triangle S_*|$. Then
$$
                  M_{\max}(a,t)-M(S)\ge\delta^2/2.
$$
Indeed let $k$ be the measure of lower points $v$ replaced by $1-v$ in the available pairs, and let $l$ be the measure of all other omitted points of $S_*$. Then $\delta=2k+l$. Missing points cost at least $l$, and a replacement costs
$$
 \frac1v-\frac1{1-v}=\frac{1-2v}{v(1-v)}\ge8(1/2-v).
$$
The last expression integrates to at least $4k^2$ by placing the exchanged set as close to $1/2$ as possible. Since $l\le1$, $4k^2+l\ge(2k+l)^2/2$.

In fact the least possible deficit at each sufficiently small prescribed distance $\delta$ is exactly $-\log(1-\delta^2)$ whenever $a<1/2<t$. The exchanged pairs cost at least
$$
 \int_{1/2-k}^{1/2}\left(\frac1v-\frac1{1-v}\right)dv=-\log(1-4k^2).
$$
For $0<\delta<\min(1/3,1-2a,2t-1)$ the function $-\log(1-4k^2)+\delta-2k$ is decreasing on $[0,\delta/2]$, by differentiation. The minimum occurs at $k=\delta/2$. Replacing the interval $(1/2-k,1/2)$ by $(1/2,1/2+k)$ realizes it. When no pairs are available the loss is at least $\delta$.

The complementary-pair argument also gives the boundary value used in [PC-MPRS-01-143](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-143). The general logarithmic-measure problem appears in [Lenstra and Pomerance, Section 9](https://math.dartmouth.edu/~carlp/aksfinal.pdf#page=31).
