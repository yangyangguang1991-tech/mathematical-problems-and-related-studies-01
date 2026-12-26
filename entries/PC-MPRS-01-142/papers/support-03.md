# A strict logarithmic bound for sets avoiding the sum one

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-142](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-142) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

## 1. The question and the bounds

Let $0<t\le 1$. Call $S\subset(0,t)$ admissible if no finite nonempty sum of its elements is 1. Repetitions are allowed. Write

$$
M(S)=\int_S\frac{dx}{x},\qquad D(x)=x-\log(1+x).
$$

**Theorem 1.** If $S$ is nonempty, open and admissible, then $a=\inf S>0$ and

$$
M(S)\le t-D(a)<t.
$$

More precisely, writing $(\ell_j)$ for the component lengths, one has

$$
M(S)+D(a)+\sum_j D(\ell_j)\le t.
$$

The empty set has mass zero. Every measurable admissible subset of $(0,t)$ also has mass strictly below $t$. For a measurable admissible set contained in $[a,t)$ with $0<a<t$, the first bound still holds.

**Theorem 2.** If $S$ has at most $n$ open interval components and is open and admissible, where $n\ge1$, then

$$
M(S)\le n\log(1+t/n).
$$

Equality holds precisely when $m=n/t$ is an integer and

$$
S=\bigcup_{j=1}^{n}\left(\frac{j}{m+1},\frac{j}{m}\right).
$$

For other values of $t$ the displayed bound is strict.

The strictness question occurs at the end of Section 9 of Lenstra and Pomerance [1]. An earlier conference report [2] already attributes strictness to Bleichenbacher. The proof here gives explicit losses. Its finite maximization and multiplier argument follow [1]. In particular the numerical upper bound in Theorem 2 also follows from their equation (9.17) and Jensen's inequality. We make no claim of publication priority.

## 2. A bound retaining the right endpoints

Suppose the set is a union of disjoint open intervals with right endpoints $t\ge b_1>\cdots>b_n>0$. Set $b_{n+1}=0$ and $d_i=b_i-b_{i+1}$. We prove

$$
M(S)\le\sum_{i=1}^n\log(1+d_i). \tag{1}
$$

Maximize the mass among admissible disjoint open intervals with right endpoints in any subset of the given list. Left endpoints are free. A nonempty interval $(u,b)$ in such a configuration has $u\ge 1/(\lfloor 1/b\rfloor+1)$. Otherwise enough copies of that reciprocal give 1. A maximizing sequence has a subsequence with the same chosen endpoints and converging left endpoints bounded away from zero. Any representation by interior points at the limit persists along the subsequence. After dropping collapsed intervals we have a maximum.

If two intervals touch at $c$, we may adjoin their common endpoint $c$. A new representation would have at least two terms since $c<1$. Perturb any occurrences of $c$ slightly in opposite directions while preserving their total, choosing all perturbations nonzero when there are at least two such occurrences. If there is only one, perturb another interior term by the opposite amount. This would give a representation before filling the point. Merge all touching intervals. Each deletion of an internal right endpoint combines adjacent spacings. The inequality

$$
\log(1+x+y)\le\log(1+x)+\log(1+y)
$$

shows that the target sum in (1) can only decrease. Deleting the largest endpoint simply drops a positive term. It therefore suffices to work with the shortened list, again denoted by $b_i$, with $b_i>u_i>b_{i+1}$ at the maximizing configuration.

Let $u=(u_i)$ and $b=(b_i)$. A given integer vector $h\ge0$, with $h_i$ the number of summands in interval $i$, produces the interval of sums $(h\cdot u,h\cdot b)$ whenever $h\ne0$. Thus the constraints are $h\cdot u\ge1$ for every $h$ with $h\cdot b>1$. In a neighborhood of $u$ only finitely many can bind, since all left endpoints are uniformly positive.

Let $\mathcal H$ be the active vectors with $h\cdot u=1$. If a direction $v$ satisfies $h\cdot v\ge0$ for all these vectors then $u+\epsilon v$ is feasible for all sufficiently small $\epsilon>0$. The right derivative of the objective is $-\sum_i v_i/u_i$ and is nonpositive. By the finite-dimensional Farkas lemma there are $p_h\ge0$ such that

$$
\sum_{h\in\mathcal H}p_h h_i=1/u_i \quad(1\le i\le n). \tag{2}
$$

This is the multiplier step of [1, Lemmas 9.14 and 9.15]. For each $h$ put $w_h=h\cdot(b-u)$. If $h_i>0$, replace one copy of interval $i$ by interval $i+1$, deleting the copy when $i=n$. The new lower sum is strictly below 1. The upper sum is at most 1 by feasibility. The same inequality holds for the empty sum. Thus

$$
w_h\le b_i-b_{i+1}=d_i \quad\text{whenever } h_i>0. \tag{3}
$$

This is the endpoint replacement in [1, Lemma 9.12]. The important point is to retain (3) for each individual endpoint.

Write $r_i=(b_i-u_i)/u_i$. The numbers $h_i u_i$ sum to 1 for each active vector, while $\sum_h p_h h_i u_i=1$ for every $i$. Jensen's inequality and (3) give

$$
\begin{aligned}
 M(S_{\max})
 &=\sum_h p_h\sum_i h_i u_i\log(1+r_i)\\
 &\le\sum_h p_h\log(1+w_h)\\
 &\le\sum_h p_h\sum_i h_i u_i\log(1+d_i)
 =\sum_i\log(1+d_i).
\end{aligned}
$$

Here the first inequality uses $\sum_i h_i u_i r_i=w_h$. Restoring the original endpoint list proves (1).

## 3. Uniform losses and the infinite union

A nonempty admissible open set contains an interval $(u,v)$. If it contained $0<y<v-u$, then with $k=\lfloor(1-v)/y\rfloor+1$ we would have $1-ky\in(u,v)$. This would represent 1. Hence $\inf S>0$.

For a finite collection of components of the original set ordered by decreasing right endpoints, the spacing $d_i$ is at least the length of component $i$. The final spacing is at least the final length plus $a$. The function $D$ is increasing, and $D(x+y)\ge D(x)+D(y)$ for nonnegative $x,y$. Formula (1) therefore bounds the mass of this finite union by

$$
b_1-\sum_i D(d_i)\le t-D(a)-\sum_i D(\ell_i).
$$

Take an increasing exhaustion by finite subunions. All terms are nonnegative. This proves the open-set assertion, including countably many components.

For a measurable admissible $V\subset[a,t)$, discard the endpoint $a$ and take a compact subset $K\subset V\cap(a,t)$. For every positive integer $j\le\lfloor 1/a\rfloor$ the compact set $jK$ of sums of $j$ terms avoids 1. Thus a sufficiently small neighborhood of $K$ in $(a,t)$ still avoids 1 in all these sumsets. Larger numbers of terms exceed 1. A finite open cover in that neighborhood and inner regularity give $M(V)\le t-D(a)$.

If $V$ has positive measure and accumulates at zero, then $V+V$ contains an open interval, by positivity and continuity of the convolution of the two indicators. To ensure that interval lies below 1, first consider $V\cap(0,1/2)$. If this part has positive measure, use it for the convolution and then add repetitions of any sufficiently small member of $V$. This contradicts admissibility. If the part below $1/2$ is null, discarding it leaves a set bounded away from zero. In either case the claimed strict bound follows. Null sets have mass zero.

## 4. Finitely many components and equality

For $k$ components, (1) and strict concavity give

$$
M(S)\le k\log(1+b_1/k)\le k\log(1+t/k)\le n\log(1+t/n).
$$

The last function of the number of components is strictly increasing for positive $t$. Equality forces $k=n$, $b_1=t$ and all spacings equal to $d=t/n$. No endpoint may be lost in the maximization, since each deletion strictly reduces the sum in (1). The original intervals themselves maximize the mass. Touching intervals are excluded by the same argument. Thus (2) and (3) apply to their left endpoints, and

$$
\sum_i r_i=\sum_h p_h w_h\le d\sum_h p_h=nd.
$$

The final identity follows by summing (2) after multiplication by $u_i$. Equality in the logarithmic bound now forces all $r_i=d$. The intervals must be $(jd/(1+d),jd)$ for $1\le j\le n$.

Put $m=1/d$. Every sum using indices with total $J$ lies in $(J/(m+1),J/m)$. All positive integral $J$ are possible by repeating index 1, and every point of that open interval is attained by $J$ such terms. Hence 1 is representable precisely when $(m,m+1)$ contains an integer. This happens exactly when $m$ is not an integer. Conversely, for integral $m\ge n$ the intervals are disjoint since $j/m<(j+1)/(m+1)$ for $j<n$. This gives the displayed admissible family and the stated mass.

For arbitrary $t$, taking $\lfloor mt\rfloor$ of these components for integral $m\to\infty$ yields masses approaching $t$. There is no positive uniform deficit depending only on $t$.

## 5. References and scope

[1] H. W. Lenstra Jr. and C. B. Pomerance, [Primality testing with Gaussian periods](https://ems.press/journals/jems/articles/16019), J. Eur. Math. Soc. 21 (2019), 1229–1269. See the published version, p. 1254 and [the authors' manuscript, Section 9](https://math.dartmouth.edu/~carlp/aksfinal.pdf#page=31). The authors give the strict finite-union bound, pose strictness for infinitely many intervals, and give the near-extremal family used above.

[2] [West Coast Number Theory conference, problem 002:01 and solution report](https://westcoastnumbertheory.org/wp-content/uploads/2018/02/wcnt-problems-2002.pdf#page=4). The report attributes strictness to D. Bleichenbacher. It does not provide the details needed to compare the quantitative bounds here. No claim of a first solution is made.
