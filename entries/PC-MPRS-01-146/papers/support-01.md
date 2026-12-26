# The log(9/4) plateau and quantitative stability

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-146](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-146) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

## 1. Statement and normalization

Call $S$ admissible if no nonempty finite sum of its elements is one, allowing repetitions. Write $M(S)=\int_S dx/x$ and let $C(a)$ be the supremum of $M(S)/t$ over $a<t\le1$ and admissible measurable $S\subseteq[a,t)$. Put
$$
 c_0=\log(9/4),\qquad I=(1/3,1/2),\qquad E=I\cup(2/3,1).
$$
For $2/7\le a\le1/3$ one has $C(a)=c_0$. The only optimal pairs are $(1/2,I)$ and $(1,E)$, with sets identified up to null sets within the admissible class. In fact, an absolute constant $K$ satisfies
$$
 \min\{|t-1/2|+|S\triangle I|,\quad 1-t+|S\triangle E|^2\}
          \le K(c_0 t-M(S)).                                \tag{1}
$$
Both exponents on the set distances are optimal. The exact left endpoint of the plateau in the wider problem is given in [PC-MPRS-01-143](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-143). The direct proof here keeps quantitative losses on the stated interval.

The two displayed models are admissible by inspection of pair and triple sums and give the stated ratios. By inclusion it suffices to take $a=2/7$. Discard $a$ itself. Four or more terms exceed one, while $1/3,1/2$ are excluded by repetition.

## 2. The full-interval deficit

For $t=1$ and $L=S\cap(a,1/2)$ the available upper part is $(1/2,1)\setminus(1-L)$. No term above one half can participate in a triple. Hence
$$
 M(S)\le \log2+\int_L f(x)\,dx,\qquad f(x)=1/x-1/(1-x).
$$
Put $A=1/3-a=1/21$, $H=1/6$ and define
$$
 X=\{s>0:1/3-s\in L\},\qquad Y=\{s>0:1/3+s\in L\}.
$$
Then $X\subset(0,A)$, $Y\subset(0,H)$ and $(X+X)\cap Y=(Y+Y)\cap X=\varnothing$. With $p(s)=f(1/3-s)$, $q(s)=f(1/3+s)$ and $D=(0,H)\setminus Y$, comparison with $E$ gives
$$
 M(S)-c_0\le\int_X p-\int_D q.
$$
For nonempty $X$ put $B=\sup X$, so $0<2B<H$. We will bound the right side by $-9B/10000$. For empty $X$ this holds with $B=0$.

**Lengths of initial segments.** Write $F(r)=|D\cap(0,r)|$. For $s\in X$, the set $Y\cap(0,s)$ misses its reflection about $s/2$, so $F(s)\ge s/2$ and $F(B)\ge B/2$. Also $F(r)\ge |X\cap(0,r)|$ for $0\le r\le B$. Indeed let $b=\inf(X\cup Y)$, take $z\in X\cup Y$ and translate the portion in $(0,r)$ of a set containing $z$ by $z$. The result misses the other portion. Both lie in $[b,r+z]$, so take $z$ down to $b$ in the length bound.

Write $2\cdot X=\{2s:s\in X\}\subset D$, $u=|(D\setminus(2\cdot X))\cap(0,B)|$ and
$$
         U=\int_0^{B/2}F(r)\,dr,\qquad V=\int_{B/2}^B F(r)\,dr.
$$
For $r\le B/2$ we have $2F(r)\ge F(2r)-u$. Integration gives $3U\ge V-Bu$.

**A lower bound for the loss.** Define $w(y)=q(y)-p(y/2)/2$ and $g(s)=p(s)-2q(2s)$. Change variables on $2\cdot X$, retaining the other missing points below $B$ with $p(y/2)/2\ge3/4$. Dropping any additional losses gives
$$
 \int_Xp-\int_Dq\le\int_{X\cap(B/2,B)}g(s)\,ds-L_0,\qquad
 L_0=\int_{D\cap(0,B)}w(y)\,dy+\tfrac34 u.
$$
Now
$$
 h(y)=-w'(y)=\frac1{(1/3+y)^2}+\frac1{(2/3-y)^2}
       +\frac1{4(1/3-y/2)^2}+\frac1{4(2/3+y/2)^2}.
$$
Each term is convex and $h'(A)<0$, so $h$ decreases on $[0,A]$. Substitution gives $h(A)>63/5$, $h(A/2)>66/5$ and $w(A)=357/3016>0$. Integration by parts yields
$$
 \begin{aligned}
 L_0&=w(B)F(B)+\int_0^B h(r)F(r)\,dr+\tfrac34u\\
    &\ge Bw(B)/2+(66/5)U+(63/5)V+\tfrac34u\\
    &\ge Bw(B)/2+17V ,
 \end{aligned}
$$
using $(3/4-22B/5)u\ge0$.

**One extra reflection.** Since $F$ is nondecreasing and 1-Lipschitz, $F(r)\ge r-B/2$ on $[B/2,B]$ and $V\ge B^2/8$. If some $s\in X\cap[3B/5,19B/25]$ exists, the bound $F(s)\ge s/2$ increases this lower estimate for $F(r)$ by $(B-s)/2$ on $[B/2,s]$ and by $s/2-(r-B/2)$ on $[s,(B+s)/2]$. Thus
$$
 V\ge B^2/8+(B-s)(3s-B)/8\ge(817/5000)B^2,
$$
by comparing both ends of a concave quadratic. Use $\nu=817/5000$ when such a point exists and $\nu=1/8$ otherwise. Since $-h(B)/2+17\nu<0$, we get $L_0/B\ge w(B)/2+17\nu B\ge w(A)/2+17\nu A$.

Writing $x=1/3-s$ gives $g(s)=2/x-1/(1-x)-2/(1-2x)$ and
$$
 g''(s)=4/x^3-2/(1-x)^3-16/(1-2x)^3<0
$$
since $x\ge2/7$. At $A$ one has $g(A)=14/15$ and $g'(A)>48$. Consequently
$$
 g(Bz)\le g(Az)\le l(z)=14/15-(16/7)(1-z)\qquad(0\le z\le1).
$$
Let $J(z)=(7/32)\max(0,l(z))^2$, the integral of the positive part of $l$ from zero to $z$. In the first case the positive contribution divided by $B$ is at most $J(1)$. In the second it is at most $J(1)-J(19/25)+J(3/5)$. Subtracting these bounds from $w(A)/2+17\nu A$ gives respectively $214943/237510000$ and $504479/237510000$, each greater than $9/10000$. This proves the claimed loss.

## 3. Other upper endpoints

Let $\Delta=c_0t-M(S)$. For $a<t\le1/3$, $\log(t/a)/t$ increases to $3\log(7/6)<c_0$, giving a uniform positive lower bound on $\Delta$.

For $1/3<t\le1/2$, compare with $(1/3,t)$. Each included $x\in(a,1/3)$ excludes $1-2x$. If this lies inside the reference interval, the excluded weight including the Jacobian is $2/(1-2x)>1/x$. Thus
$$
 M(S)\le\log(3t)+\max(0,\log((1-t)/(2a))).
$$
For $t<1-2a$ and $t\le7/20$ this is at most $\log(3(7/20)(13/20)/(2a))<c_0/3$. For $7/20<t<1-2a$ use $\log(3/(8a))<(7/20)c_0$. Both ranges have a uniform gap.

For $1-2a\le t\le1/2$ let $U=S\cap(a,1/3)$ and $W=(1/3,t)\setminus S$. Now every reflected exclusion counts, so
$$
 \Delta\ge c_0t-\log(3t)+\int_U(2/(1-2x)-1/x)\,dx
                   + |W|-2|U|.
$$
Here $|W|\ge2|U|$, the integrand is at least $7/6$ and $c_0t-\log(3t)\ge(2-c_0)(1/2-t)$. This bounds $|t-1/2|+|S\triangle I|$ by a constant times $\Delta$.

For $1/2<t\le1-a$ fill the permitted upper part. The base mass is $\log(2t)$ and the effective weight on $L$ is $f_t(x)=1/x-\mathbf1_{\{x>1-t\}}/(1-x)$. The choice $L=I$ gives total mass
$$
 M_0(t)=\log(3/2)+\max(0,\log(3t/2)).
$$
Again each added $x\in(a,1/3)$ excludes $1-2x$. Its net contribution is bounded by $f_t(x)-2f_t(1-2x)$, nonpositive for $x\ge t/2$ and at most $2/x-2/(1-2x)$ otherwise. The latter is nonnegative and integrates over $(a,1/3)$ to $D_0=\log(343/324)$. For $t\le2a$, $M(S)\le M_0(t)=c_0/2$ so $t-1/2\le\Delta/c_0$. Truncation at one half costs at most $2(t-1/2)$ in mass and gives the short-model estimate just proved. For $2a<t\le2/3$ use $c_0/2+D_0<(4/7)c_0$, and for $2/3<t\le5/7$ use $\log(45/28)+D_0<(2/3)c_0$. These strict rational logarithmic comparisons give uniform gaps.

## 4. Stability near one

When $t\ge1-a$ enlarge $S$ by $(t,1)$ to obtain an admissible $T$. Write $D_1=c_0-M(T)$. By Section 2,
$$
 0\le D_1=\Delta+c_0(1-t)+\log t\le\Delta-(1-c_0)(1-t).
$$
Discarding $T\cap(a,1/3)$ costs at most $B/a\le10000D_1/(9a)$ in mass by Section 2 applied to $T$. Denote the remainder by $T'$. The complementary-pair estimate in Section 2 of [PC-MPRS-01-144](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-144), also included under the title **Complementary pairs and stability**, gives $|T'\triangle E|^2\le2(c_0-M(T'))$. Indeed swapping a lower point $x$ for $1-x$ costs at least $8(1/2-x)$, so a total exchanged length $k$ costs at least $4k^2$, and all other omissions cost at least their length. It follows that $|T\triangle E|^2=O(D_1)$, since $|T\triangle T'|\le B$. This proves the full-model part of (1) as $|T\triangle S|\le1-t$. On the remaining ranges with a uniform gap, (1) follows from boundedness of the left side.

Deleting a short interval from $I$ at $t=1/2$ gives a linear deficit. At $t=1$, replacing $(1/2-\epsilon,1/2)$ in $E$ by $(1/2,1/2+\epsilon)$ for $0<\epsilon<1/6$ preserves admissibility and gives deficit $-\log(1-4\epsilon^2)$. This proves sharpness of both exponents. The underlying restriction here is a fixed total of one. Problems about the homogeneous equation $x+y=3z$, such as the work of [Plagne and de Roton](https://arxiv.org/abs/1211.3341), have different constraints.
