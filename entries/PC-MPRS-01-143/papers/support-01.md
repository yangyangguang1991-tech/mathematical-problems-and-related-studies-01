# Two extremal families at a fixed upper endpoint

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-143](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-143) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

## 1. The two maximizing families

For $1/4\le a\le1/3$ let $F(a)$ denote the supremum of $M(S)=\int_S dx/x$ over admissible measurable $S\subseteq[a,1)$. Admissible means no nonempty finite sum equals one. Summands may repeat. Set
$$
 c_0=\log(9/4),\qquad d(a)=\log\frac1{18a^2(1-2a)(1-a)} .
$$
**Theorem.** We have $F(a)=\max(c_0,d(a))$. Let $\alpha$ denote the unique root of $81a^2(1-2a)(1-a)=2$ in $(1/4,1/3)$. The extremizers among admissible representatives, up to null sets, are precisely
$$
 \begin{aligned}
 S_0&=(1/3,1/2)\cup(2/3,1) &&(a\ge\alpha),\\
 S_a&=(a,1/3)\cup(1-2a,1/2)\cup(2a,2/3)\cup(1-a,1) &&(a\le\alpha).
 \end{aligned}
$$
Empty intervals are dropped. At $\alpha$ both choices occur.

**Reduction.** Remove $a$ if present. Four or more terms now exceed one, and repetitions exclude $1/3$ and $1/2$. Write $L=S\cap(a,1/2)$. Given $L$, fill $(1/2,1)\setminus(1-L)$, since any term above one half together with two others exceeds one. Consequently
$$
 M(S)\le\log2+\int_L f(x)\,dx,\qquad f(x)=1/x-1/(1-x),
$$
with equality exactly when the allowed upper part is filled almost everywhere. Introduce the offsets
$$
 X'=\{1/3-x:x\in L,\ x<1/3\},\quad
 Y'=\{x-1/3:x\in L,\ x>1/3\}.
$$
Triple sums are excluded precisely by $(X'+X')\cap Y'=(Y'+Y')\cap X'=\varnothing$. Both displayed models satisfy these conditions and the pair restriction. Integration gives $c_0$ and $d(a)$ respectively.

If $X'$ is empty the first model gives the bound and the unique equality class, since $f>0$ below one half. Otherwise put $B=\sup X'\le1/3-a$. Then $0<2B\le1/6$. Write
$$
 \begin{aligned}
 X&=X'/B,\qquad Y=(Y'/B)\cap(0,2),\qquad D=(0,2)\setminus Y,\\
 p_b(s)&=f(1/3-bs),\qquad q_b(s)=f(1/3+bs).
 \end{aligned}
$$
Now $X\subset(0,1]$, $\sup X=1$ and $(X+X)\cap Y=(Y+Y)\cap X=\varnothing$. Comparison with $S_0$ gives
$$
 M(S)-c_0\le B\left(\int_Xp_B-\int_Dq_B\right).
$$
Equality also requires $Y'$ to fill $(2B,1/6)$ almost everywhere.

For $0\le b\le1/12$ let
$$
 G(b)=\int_0^b f(1/3-s)\,ds-\int_0^{2b}f(1/3+s)\,ds=d(1/3-b)-c_0.
$$
Since $f$ is strictly decreasing, $G'$ is strictly increasing. We have $G(0)=0$, $G'(0)<0$ and $G(1/12)>0$. Thus there is one positive root $\beta=1/3-\alpha$, and $G$ is strictly increasing from that root onwards. For positive $b$ the sign of $G(b)$ is the sign of $-1+18b-9b^2-54b^3$, by clearing positive factors after exponentiation. Substitution gives $57805/10^6<\beta<57806/10^6$.

With $p=p_\beta$ and $q=q_\beta$, we will prove
$$
            \int_Xp\le\int_Dq,\qquad
 \text{with equality only for } |X|=1,\ |Y|=0.              \tag{1}
$$
For $B<\beta$, $p_B\le p$ and $q_B\ge q$. This gives strict loss when $X$ has positive measure by strict increase of $p_b(s)$ in $b$ for $s>0$. If $|X|=0$, reflection in Section 2 gives $|D|\ge1/2$. For $B\ge\beta$, use $\int_0^1p=\int_0^2q$ to rewrite (1) as $\int_Yq\le\int_{(0,1)\setminus X}p$. This inequality persists when $\beta$ increases to $B$, with equality still requiring the same full and null sets. Hence $M(S)-c_0\le G(B)\le G(1/3-a)$. Equality requires $B=1/3-a$ and gives the second model, by the filling conditions above.

## 2. Five length estimates

Let $x=|X|$, $h=1-x$, $c=\inf X$. All lengths below are Lebesgue measures.

**Reflection.** For $s\in X$, $Y\cap(0,s)$ is disjoint from its reflection about $s/2$. Taking limits as $s$ approaches one and $c$ respectively gives $|Y\cap(0,1)|\le1/2$ and $|D\cap(0,c)|\ge c/2$.

**Initial segments.** For $0\le r\le1$,
$$
 |X\cap(0,r)|+|Y\cap(0,r)|\le r.
$$
Take $z\in X\cup Y$. Translate the part in $(0,r)$ of a set containing $z$ by $z$, leaving the other part fixed. The resulting sets are disjoint by the forbidden sums and lie in $[\inf(X\cup Y),r+z]$. Let $z$ approach the infimum. This argument also works without the normalization and for arbitrary $r>0$.

**Doubling.** We have
$$
              |D\cap(2c,2)|\ge\min(3x,x+1-c).
$$
Take compact $K\subset X$ approximating $x$ in measure and add points of $X$ near both ends so that its diameter approaches $1-c$. The set $K+K$, apart from possible endpoints, is contained in $D\cap(2c,2)$. Apply
$$
             |K+K|\ge |K|+\min(2|K|,\operatorname{diam}K)
$$
and pass to the limit. This avoids any measurability assumption on $X+X$. The compact inequality is the diagonal case of the estimates of [Ruzsa](https://doi.org/10.1007/BF01351772). For its exact statement see [Franchi, Gowers and Yip, Corollary 3.15](https://arxiv.org/pdf/2607.06073#page=16).

For completeness, translate $K$ to have endpoints $0,L$. Assume $L>0$ and project modulo $L$. The sum of the projected set with itself has length at least $\min(2|K|,L)$. Indeed divide the circle into $p$ half-open cells of equal length, $p$ prime, and let $I$ index the occupied cells. The Cauchy--Davenport theorem gives $|I+I|\ge\min(2|I|-1,p)$ in the cyclic group. Cells indexed by $I+I$ lie within $2L/p$ of the compact projected sumset, and $|I|L/p\ge |K|$. Pass to the limit along primes. Almost every point in the projection of $K$ contributes a second lift in $K+K$ because both $K$ and $K+L$ lie there. This proves the compact inequality, with $L=0$ immediate.

**The central interval.** If $2x>1-c$, then
$$
                 (2h,2-2(h-c))\subset X+X .
$$
For any $y$ there, the enclosing intervals of $X$ and $y-X$ have union of length at most $1-c+|y-(1+c)|<2x$, forcing intersection.

**Translation at one.** Almost every point of $(Y\cap(1,2))-1$ lies outside $X$. For $s\in X$ approaching one, $s+X$ is disjoint from $Y$. Use continuity of translation in $L^1$.

## 3. The weights and the sparse case

The rational enclosure for $\beta$ gives $p(1)<9/4$, $2/5<q(2)<1/2$, $-q'(2)>23/50$ and $q(1)<19/20$. Convexity of $f$ on $(0,1/2)$ gives the chord and tangent bounds
$$
 p(s)\le3/2+3s/4,\qquad
 2/5+(23/50)(2-s)\le q(s)\le3/2-s/2
$$
on $[0,1]$ and $[0,2]$ respectively. For $0<h\le1$,
$$
                    \int_0^h(p-q)>\frac{16}{25}h^2.         \tag{2}
$$
Indeed $p(s)-q(s)=2\beta s((1/9-\beta^2s^2)^{-1}+(4/9-\beta^2s^2)^{-1})$ and $45\beta/4>16/25$.

Suppose $2x\le1-c$, so $x\le1/2$. The missing set $D$ has measure at least $3x$, with at least $1/2$ in $(0,1)$. Put $v=\max(0,3x-1/2)$. The decreasing weight gives the least possible cost under these length constraints by placing half a unit in $(1/2,1)$ and the rest in $(2-v,2)$. Therefore
$$
 \int_Dq\ge39/80+2v/5+23v^2/100,\qquad
 \int_Xp\le9x/4-3x^2/8.
$$
For $x\le1/6$ the right side is at most $3/8<39/80$. For $x\ge1/6$ the difference of the bounds is a quadratic in $x$ with positive leading coefficient and negative discriminant. Thus (1) is strict here.

## 4. The dense case

Suppose $2x>1-c$. The disjoint estimates on $D$ in $(0,c)$ and $(2c,2)$ give $|Y|\le h+c/2$. If $|Y|\le h$, rearrangement gives $\int_Yq\le\int_0^h q\le\int_0^h p\le\int_{(0,1)\setminus X}p$, strictly for $h>0$ by (2). Otherwise put $z=|Y|-h>0$, so $2z\le c$, and write
$$
       w=1-2(h-c)>c,\qquad V=(Y\cap(1+w,2))-1.
$$
By translation at one, $V$ lies in $(c,1)\setminus X$ up to a null set, so $|V|\le h-c$.

**When $h\le1/2$.** The central interval leaves only $U=Y\cap(0,2h)$ and $1+V$ up to endpoints. The initial-segment estimate gives $|U|\le |(0,2h)\setminus X|\le h$. Thus $z\le |V|$. If $w\ge2h$, the two disjoint portions of the complement of $X$ that bound $|U|$ and $|V|$ have total length at most $h$, a contradiction. Hence $w<2h$, so $c<2h-1/2$ and $z<h-1/4$. Separate length $z$ from $1+V$ and rearrange the rest to obtain
$$
 \int_Yq\le\int_0^h q+zq(1+w)\le\int_0^h q+z(1/2+h-2z).
$$
The quadratic increment increases on $[0,h-1/4]$ since $h\le1/2$. It is at most $(h-1/4)(1-h)<16h^2/25$ by completing the square. Now (2) gives strict inequality in (1).

**When $h>1/2$.** The part of $Y$ below one has length at most $1/2$, the part from one to $2h$ has length at most $2h-1$, and the rest lies in $1+V$ up to endpoints. Hence $z\le2h-1/2-c$. Together with $2z\le c$ this gives $3z\le2h-1/2\le2h^2$. Separate length $z$ from $Y\cap(1,2)$ and rearrange to get
$$
 \int_Yq\le\int_0^h q+zq(1)<\int_0^h q+(19/30)h^2<\int_0^h p.
$$
This proves (1) and completes the equality classification. The extension to a variable upper endpoint is in [PC-MPRS-01-143](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-143).
