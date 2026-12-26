# Right endpoints, full-interval bounds and stability

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-144](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-144) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

## 1. Intervals and a concave function

Call $S\subset(0,1)$ admissible if no finite nonempty sum of its elements equals one, with repetitions allowed. For measurable sets put
$$
 M(S)=\int_S\frac{dx}{x},\qquad
 C(a)=\sup_{a<t\le1,\ S\subseteq[a,t)} M(S)/t,\qquad
 F(a)=\sup_{S\subseteq[a,1)} M(S).
$$
Both suprema are over measurable admissible sets. Assume $0<a<1$. Define
$$
 \Phi(z)=-\frac{z\log z}{1-z}=\int_0^1\frac{z\,ds}{(1-s)z+s},\quad
 \Phi(0)=0,\qquad \Phi(1)=1 .
$$
The continuous extension is increasing and strictly concave. On $(0,1]$ the integral yields
$$
 \frac12\le\Phi'(z)\le\frac1{2z^2},\qquad
 -\Phi''(z)\ge 2\int_0^1s(1-s)\,ds=\frac13.
$$
Consequently for $0<z<1$ and $0\le y\le1$,
$$
 \Phi(y)\le\Phi(z)+\Phi'(z)(y-z)-(y-z)^2/6. \tag{1}
$$
There is a unique $c_*(a)\in(0,1)$ satisfying $c_*=\Phi(1-ac_*)$, by monotonicity and the endpoint signs. The tangent at one gives $c_*\le2/(2+a)$. Also $c_*<\log(1+a)/a$ because $c_0=\log(1+a)/a>1/(1+a)$ gives $\Phi(1-ac_0)<\Phi(1/(1+a))=c_0$.

Finite unions of open intervals suffice for the suprema. For compact $K\subset S\cap(a,t)$, each sumset $jK$ for $1\le j\le1/a$ has positive distance from one. Take a finite cover by intervals centered on $K$ with radius smaller than each distance divided by $j$ and small enough to stay in $(a,t)$. Longer sums exceed one. By inner regularity the mass omitted can be made arbitrarily small, and by decreasing the radius so can the measure added outside $K$. This allows approximation in symmetric difference as well.

Write the components $(u_i,b_i)$ in decreasing order, $B=b_1$, $b_{n+1}=0$ and
$$
 \ell_i=b_i-u_i,\quad r_i=\ell_i/b_i,\quad z_i=1-r_i,\quad
 s_i=\ell_i/u_i,\quad P=\sum r_i,\quad Q=\sum s_i .
$$
All multiplicity vectors in what follows are nonzero and have nonnegative integer coordinates. Avoidance means $h\cdot b\le1$ or $h\cdot u\ge1$ for each $h$, since the open interval between the sums gives exactly the attainable values. Touching intervals can be merged. In a new representation with $j\ge2$ terms add a small common increment to the first $j-1$ terms and subtract their total increment from the last. Avoiding finitely many exceptional increments gives a representation before merging. Merging leaves $M$ unchanged and increases $Q$, as endpoint ratios multiply.

**Auxiliary inequality.** One has $Q\le B$ even at prescribed intervals. To prove this, maximize $Q$ allowing any subset of the original right endpoints, without the cutoff $a$. For each retained endpoint, repetitions require $u_i\ge1/(\lfloor1/b_i\rfloor+1)$. Take a subsequence with fixed list and convergent left endpoints, dropping collapsed intervals. The avoidance disjunctions persist, and a maximum with strict gaps results. Use the notation above for this maximum. Put $d_i=b_i-b_{i+1}$. At a contact $h\cdot u=1$, replacing one occurrence of $i$ by $i+1$ or deleting it at the bottom reduces the lower sum. The new upper sum is therefore at most one, giving $w=h\cdot\ell\le d_i$ whenever $h_i>0$. For
$$
 v_i=u_i(d_i-s_i)/(1+s_i)
$$
we have $h\cdot v\ge0$. Indeed, the weights $h_i u_i$ sum to one and average $s_i$ to $w$. The weighted mean of $(1+d_i)/(1+s_i)$ is at least $(1+w)/(1+w)=1$ by convexity of the reciprocal. Small positive steps in $v$ are feasible, since locally the lower endpoints stay uniformly positive and only finitely many constraints matter. The derivative of $Q$ is $Q-B\le0$. This proves the assertion since the largest retained endpoint cannot increase.

In particular $M<B$ for every nonempty finite family. The identity $M=\sum s_i\Phi(z_i)$ gives a probability distribution with weights $s_i/B$ at $z_i$ and $1-Q/B$ at zero. Its mean is $P/B$ and its mean value of $\Phi$ is $M/B$.

## 2. Varying both endpoints

With at most $N$ components maximize $M/B$ inside $(a,1)$. The maximum $c$ exists and is positive. A single interval above $\max(a,1/2)$ gives positivity. Pass to converging endpoints and drop collapses, which can only lower the denominator. Merge touching intervals. Now $0<c<1$. With the left endpoints fixed, the same family maximizes $M-cB$.

Let $R=\max r_i$. For every upper contact $g\cdot b=1$, put $D_g=1-g\cdot u$. Adding one copy of the bottom interval gives $D_g\le u_n$. Replacing any occurrence of $i>1$ by $i-1$ gives $D_g\le u_{i-1}-u_i$. Moreover $D_g=\sum g_i b_i r_i\le R$. Set
$$
 e_1=\min(u_n,R),\qquad e_i=u_{i-1}-u_i\quad(i>1),\qquad
 v_i=b_i(r_i-e_i).
$$
Then $g\cdot v\le0$ on all these contacts since $g\cdot b=1$ and $e_i\ge D_g$ on the support. This includes the upper constraint when $B=1$. Thus a sufficiently small positive step in $v$ is feasible. The derivative of $M-cB$ is nonpositive, giving
$$
 \begin{aligned}
 P&\le c\ell_1+(1-cB)e_1+u_1-u_n\\
  &=B(1-cu_n)-(1-c)\ell_1-(1-cB)(u_n-R)_+ .
 \end{aligned} \tag{2}
$$
It follows that
$$
      c\le\Phi(P/B)\le\Phi(1-ac),\qquad C(a)\le c_*(a)
$$
by Jensen and finite approximation. In particular $M(S)\le t c_*(a)$ for each allowed $t$. The maximum used to prove this is free to change the largest right endpoint. The full-interval problem admits a different choice of the top direction.

## 3. The full interval and equality for measurable sets

We claim
$$
                  F(a)\le \Phi(1-a).
$$
Equality of the supremum holds precisely when $a=1/(m+1)$ for an integer $m\ge1$. In that case the only extremal set, up to null sets within the admissible class, is
$$
 E_m=\bigcup_{j=1}^m \left(\frac j{m+1},\frac jm\right).
$$
Furthermore, at this cutoff there is a constant $K_m$ such that every admissible measurable $S\subseteq[a,1)$ satisfies
$$
            |S\triangle E_m|\le K_m\big(\Phi(1-a)-M(S)\big)^{1/3}. \tag{3}
$$

**The upper bound.** Enlarge any finite competitor by $(\max(a,1-a),1)$. Such an added term and any other term have sum greater than one. Merge touching intervals. Maximize $M$ allowing any subset of the resulting left endpoints and requiring that the top interval cover the original top interval, with right endpoint one. Compactness, removal of collapses and merging again apply. The top interval cannot collapse and merging can only increase its coverage. Thus a separated maximizer exists.

At a separated maximizer $B=1$, any upper contact using the first interval is just a single copy of it. In Section 2 take $e_1=\ell_1$, so $v_1=0$, and keep the other $e_i$ as before. The derivative of $M$ is $P-\ell_1-u_1+u_n=P-1+u_n\le0$. Thus $M\le\Phi(P)\le\Phi(1-a)$. Approximation proves the bound for measurable sets. For integral $m$ the model $E_m$ is admissible since total index $J$ would have to satisfy $m<J<m+1$. Its mass is $m\log(1+1/m)=\Phi(1-a)$.

**Control of near maximizers.** Fix $a$, write $z=1-a$, and suppose $M(S)\ge\Phi(z)-\epsilon$ for sufficiently small $\epsilon>0$. Choose a finite approximant in symmetric difference at most $a\epsilon$, then enlarge it at the top as above. Call the resulting set $U$. It has mass at least $\Phi(z)-2\epsilon$. The enlargement changes the approximant in measure by at most $2\epsilon$, since all mass is bounded above by $\Phi(z)$ and the density $1/x$ is at least one.

Repeat the right-endpoint optimization with the covering condition and with objective
$$
                     M(T)-\lambda |T\triangle U|,\qquad
                     \lambda=\epsilon^{2/3}.
$$
The penalty is continuous under endpoint convergence and invariant under filling a point. The maximizer $T$ has mass at least $\Phi(z)-2\epsilon$ and $|T\triangle U|\le2\epsilon/\lambda$. For its endpoints the preceding direction has $\sum|v_i|\le P+\sum e_i\le2$. Hence $P\le1-u_n+2\lambda$ by the Lipschitz bound for the penalty. Apply (1) to its distribution, now with $B=1$. It follows that
$$
 \Phi'(z)(u_n-a)+\frac16\left((1-Q)z^2+\sum s_i(z_i-z)^2\right)
                \le2\epsilon+2\lambda\Phi'(z). \tag{4}
$$
Consequently $u_n=a+O_a(\lambda)$ and $Q=1+O_a(\lambda)$. The components with $r_i<a/2$ contribute $O_a(\lambda)$ in total to $Q$ and to ordinary measure. Each remaining component has $s_i\ge a/2$, so there are at most $2/a$ of them. For each, $z_i=z+O_a(\sqrt\lambda)$ and $s_i=a/z+O_a(\sqrt\lambda)$. If their number is $k$ then
$$
                          1=ka/z+O_a(\sqrt\lambda).
$$
If the supremum equals the bound, taking arbitrarily small $\epsilon$ forces $z/a=m$ to be an integer, with $k=m$ for all sufficiently small $\epsilon$.

At $a=1/(m+1)$ we also need a large component at the bottom. Because the top interval covers the original added interval, it has $r_1\ge a$. It is therefore one of the $m$ large components. Take the union $W$ of the large components alone. Its mass is at least $\Phi(z)-O_a(\lambda)$ and it has top endpoint one. The upper bound just proved with cutoff $a'=\inf W$ gives $\Phi(1-a')\ge M(W)$, hence $a'=a+O_a(\lambda)$ by $\Phi'\ge1/2$. Its lowest interval has right endpoint $a'/(z+O_a(\sqrt\lambda))=1/m+O_a(\sqrt\lambda)$.

For $0\le j<m$, subtracting $m-j$ copies of that lowest open interval from one gives a forbidden interval with endpoints $j/m+O_a(\sqrt\lambda)$ and $(j+1)/(m+1)+O_a(\sqrt\lambda)$. These cover the complement of $E_m$ up to measure $O_a(\sqrt\lambda)$. Thus $|W\setminus E_m|=O_a(\sqrt\lambda)$ and its excess logarithmic mass obeys the same bound since $x\ge a$. Comparing the two masses now gives $|E_m\setminus W|=O_a(\sqrt\lambda)$. Accounting for the dropped components and the two approximations yields (3), since $\sqrt\lambda=\epsilon/\lambda=\epsilon^{1/3}$. Arbitrarily small error budgets handle exact equality, and increasing $K_m$ covers larger deficits. The assertion is only about admissible representatives. Arbitrary null additions need not preserve avoidance.

For $t\ge1-a$ any competitor at endpoint $t$ can be extended by $(t,1)$ if $a\le1/2$. In that case $M(S)\le\Phi(1-a)+\log t\le t\Phi(1-a)$, strictly in the last inequality for $t<1$. This explains why the part of the variable-endpoint problem below $1-a$ requires separate analysis.

## 4. A plateau at every reciprocal cutoff below one half

For every integer $m\ge2$ there is $\tau_m>0$ such that
$$
  F(a)=m\log(1+1/m)\qquad
   \left(\frac1{m+1}-\tau_m\le a\le\frac1{m+1}\right).
$$
Only $E_m$ attains the value up to null sets among admissible representatives. In this entire interval there is a constant $c_m>0$ such that
$$
 M(E_m)-M(S)\ \ge\ c_m\,|S\triangle E_m|^{p_m},
 \qquad p_2=2,\qquad p_m=1\quad(m\ge3).                     \tag{5}
$$
Both exponents are sharp. This concerns $F$ with upper endpoint one. The problem defining $C$ allows the upper endpoint to vary.

**Localization.** Fix $m$, put $L_i=i/(m+1)$ and $R_i=i/m$, and write $\delta=|S\triangle E_m|$. At first assume $0<\delta$ sufficiently small and $S\subset [L_1/2,1)$. We claim that (5) then holds without any closer restriction on the cutoff.

Except in the final gap, every point of $S$ outside the model lies within $O_m(\delta)$ of a model endpoint. Indeed, in the gap $(R_j,L_{j+1})$ with $0\le j<m$ and $R_0=0$, put $k=m-j$. A point $x$ in that gap satisfies $y=(1-x)/k\in(L_1,R_1)$. For $k\ge2$, if the distance of $y$ from both ends is greater than $4k\delta$, one can realize $ky$ by $k$ terms of $S$ in the first interval. Choose $k-2$ terms within $\delta$ of $y$, which is possible since the omitted measure is at most $\delta$. For the last two, reflect one copy of $(y-2k\delta,y+2k\delta)$ about the midpoint of the required sum. The overlap has length at least $4k\delta-(k-2)\delta>2\delta$, so the two missing sets cannot cover it. This contradicts admissibility. For $j=0$ the neighborhood of zero is excluded by the lower cutoff. For $k=1$, a hole in the first interval can allow an isolated point anywhere in the reflected gap. We handle that gap separately below.


Choose a fixed radius $h>0$, small in terms of $m$, so the windows of radius $h$ around all endpoints are disjoint, with $h$ less than a quarter of the shortest gap or component length and $h<L_1/4$. Outside these windows any gain in the final gap corresponds under $x\mapsto1-x$ to a missing point of the first interval outside the windows. The gain lies above $1/2+h$ and the loss below $1/2-h$, up to endpoints. Thus outside the windows the mass deficit is at least a positive constant depending on $h$ times the measure of the symmetric difference there.

**Signed lengths at the endpoints.** At upper endpoints use coordinates $s=x-R_i$ and put $r=m$. At lower endpoints use $s=L_i-x$ and put $r=m+1$. In either case, write $A_i$ for the occupied coordinates in $(-h,h)$, and put
$$
 p_i=|A_i|-h,\quad q_i=\sup A_i,\quad
 G_i=|A_i\cap(0,h)|,\quad H_i=|(-h,0)\setminus A_i|.
$$
Thus $p_i=G_i-H_i\le q_i$ and $|p_i|\le\delta$. The sets are nonempty for small $\delta$. We use fresh symbols for each of the two lists. Every list of indices with total $r$ forbids a choice of coordinates from the indicated sets summing to zero. We claim
$$
 \sum_{j=1}^k p_{i_j}\le0\qquad (i_1+\cdots+i_k=r).          \tag{6}
$$
For a single index this is the upper endpoint one, and for two indices reflect the second set about zero. For $k\ge3$ we have the stronger inequality
$$
       p_{i_1}+p_{i_2}+\sum_{j=3}^k q_{i_j}\le0.             \tag{7}
$$
Indeed every index in such a list is at most $r-2$. Its outer window therefore avoids the exceptional gap, so $-\delta\le q_i$ and $q_i=O_m(\delta)$. Choose the last $k-2$ coordinates arbitrarily close to their suprema and let their sum be $s$. The two intervals $(-h,q_{i_1})$ and $-s-(-h,q_{i_2})$ overlap in length $(s+q_{i_1}+q_{i_2})_+$ because all three parameters are small compared with $h$. The missing lengths in these intervals sum to $q_{i_1}-p_{i_1}+q_{i_2}-p_{i_2}$. They cover the overlap, even if the indices agree, since repetitions are allowed. Taking a limit proves (7).

**Positive weights on the constraints.** In either list, (6) implies
$$
                 -\sum_{i=1}^m\frac{p_i}{i}
                    \ge c'_m\sum_{i=1}^m|p_i|              \tag{8}
$$
with $c'_m>0$. Average the corresponding inequalities over the cycle lengths of all permutations of $r$ objects. When $r=m+1$, assign contribution zero to a single cycle of length $m+1$. The expected count of $i$-cycles is $\binom ri(i-1)!(r-i)!/r!=1/i$. Vanishing of the average forces every admissible partition to have zero contribution. Using all ones and then one part $i$ with the rest ones gives $p_i=0$ for each $i$. Compactness on $\sum|p_i|=1$ proves (8).

If $r\ge3$, then for $i\le r-2$ use $i$ and $r-i$ ones, leaving $i$ among the last terms in (7). Thus $q_i\le-(r-i)p_1$, so $G_i\le r\sum|p_j|$. The gain $G_{r-1}$ is at most $H_1$ by reflection. A possible $G_r$ is zero. Hence
$$
                \sum_i(G_i+H_i)\le C'_m\sum_i |p_i|.       \tag{9}
$$
The constants in (8) and (9) are independent of $h$. The mass deficit in this list of windows equals $-r\sum p_i/i$ with error at most $O_m(h)\sum(G_i+H_i)$ by the derivative of $1/x$. Taking $h$ sufficiently small gives a linear lower bound on this part of the symmetric difference.

For $r=2$ in the upper list, $p_1\le0$ by reflection and $p_2\le0$ at the top. In each upper window the mass deficit is at least
$$
          -p_i/R_i+(G_i^2+H_i^2)/2.
$$
Indeed the reciprocal weight changes by at least the distance to the endpoint on either side in $(0,1)$, and a set of length $v$ on a half-line has first moment at least $v^2/2$ about its endpoint. This supplies a quadratic lower bound. Combining all regions proves the local claim.

**Passing to the plateau.** If uniform localization failed for arbitrarily small cutoff extensions and mass errors, we could choose admissible $S_j\subseteq[L_1-1/j,1)$ of mass at least $M(E_m)-1/j$ staying a fixed distance from $E_m$ in measure. Cutting at $L_1$ costs $O_m(1/j)$ in mass and measure, contradicting (3). Thus for some positive extension and positive mass tolerance every near maximizer is in the local range. Choose the extension smaller than $L_1/2$. Sets outside the mass tolerance already satisfy (5) after reducing the constant. This proves (5) and the equality statement.

Deleting an interval of length $\delta$ from the model shows sharpness for $m\ge3$. When $m=2$, replace $(1/2-\delta,1/2)$ by $(1/2,1/2+\delta)$ in $E_2$ for $0<\delta<1/6$. Pair sums avoid one by reflection and three or more terms exceed one. The distance is $2\delta$ and the deficit equals $-\log(1-4\delta^2)$. Hence no exponent smaller than two suffices in that case.

## Comparison with related arguments

The maximization over left endpoints and the replacement of a term in an active sum come from [Lenstra and Pomerance, Section 9](https://math.dartmouth.edu/~carlp/aksfinal.pdf#page=31). Their examples include the equally spaced right endpoints used here. The [West Coast Number Theory report](https://westcoastnumbertheory.org/wp-content/uploads/2018/02/wcnt-problems-2002.pdf#page=4) attributes qualitative strictness to Bleichenbacher. Section 1 maximizes the auxiliary sum itself, as in [PC-MPRS-01-141](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-141), and Section 2 varies right endpoints. All required estimates are included above. Sections 1 and 2 are shared with [PC-MPRS-01-136](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-136). For explicit values in a specified range, see [PC-MPRS-01-146](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-146) with the upper endpoint fixed and [PC-MPRS-01-143](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-143) with a variable endpoint.
