# An endpoint inequality for sets avoiding the sum one

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-137](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-137) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

## Statement

Call a union $S$ of pairwise disjoint open intervals in $(0,1)$ admissible when no nonempty finite sum of elements of $S$ equals $1$. Repetitions are allowed. Write $(u_i,b_i)$ for the intervals and $B=\sup S$. Touching at endpoints is allowed. We assume $S$ is nonempty.

**Theorem.** Every such family satisfies

$$
 Q(S)=\sum_i (b_i/u_i-1)\le B. \tag{1}
$$

For a finite family, equality occurs precisely for

$$
 E_{m,n}=\bigcup_{j=1}^n\left(\frac{j}{m+1},\frac{j}{m}\right),
 \qquad 1\le n\le m,\quad m,n\text{ integers}. \tag{2}
$$

The inequality for a countable family follows by taking finite subfamilies. This note proves the finite result. [PC-MPRS-01-137](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-137) treats equality for countable families and proves linear stability.

The [preliminary version of Lenstra and Pomerance, Section 7](https://math.dartmouth.edu/~carlp/PDF/complexity12.pdf#page=29), uses the endpoint bound for finite truncations after deriving (7.8) at left endpoints chosen to maximize logarithmic measure. Compare [Gauthier Umaña, Proposition 3.7](https://www.math.u-bordeaux.fr/~ybilu/algant/documents/theses/gauthier.pdf#page=69) and the [final manuscript, (9.10)](https://math.dartmouth.edu/~carlp/aksfinal.pdf#page=28) and [(9.17)](https://math.dartmouth.edu/~carlp/aksfinal.pdf#page=31) of the [JEMS article](https://ems.press/journals/jems/articles/16019). The logarithmic bound passes to the original intervals by definition. For the auxiliary endpoint bound a separate argument is needed since the two maximizations can differ, as shown in [PC-MPRS-01-145](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-145). We maximize $Q$ directly. The replacement is Lemma 9.12 with reversed numbering. The examples (2) already occur in the source.

## 1. A maximizer with prescribed possible right endpoints

Fix the original finite list of right endpoints. Maximize $Q$ over disjoint admissible families using any subset of that list. Every interval satisfies

$$
 u_i\ge\frac1{\lfloor1/b_i\rfloor+1}\ge\frac{b_i}{1+b_i}. \tag{3}
$$

Otherwise the first reciprocal strictly below $b_i$ belongs to the interval and repeated copies give one. Along a maximizing sequence pass to a subsequence with the same chosen list and with all left endpoints convergent. They stay bounded away from zero. Any representation by interior points in the limit would persist along the sequence. Dropping collapsed intervals preserves the limit value. This proves existence and the given positive value excludes an empty maximizer.

If two intervals touch, filling their common endpoint preserves admissibility. In a new representation with $k$ terms we would have $k\ge2$, since the shared endpoint is below one. Perturb the first $k-1$ terms by the same small amount and the last term by its compensating opposite, avoiding the finitely many perturbations hitting the shared endpoint. This gives a representation before merging. For touching intervals with relative lengths $s,s'>0$, merging increases $Q$ by $ss'$, since the two endpoint ratios multiply. Thus the maximizing intervals have strict gaps. No claim of such an increase is needed for overlapping intervals.

Renumber this maximizing family from bottom to top. Set $b_0=0$ and $b_{i-1}<u_i<b_i$ for $1\le i\le n$. Its largest endpoint $b_n$ is at most the original $B$.

## 2. A feasible direction

Let $d_i=b_i-b_{i-1}$ and $s_i=b_i/u_i-1$. A nonzero vector $h$ of nonnegative integers gives precisely the open interval of sums $(h\cdot u,h\cdot b)$. Thus $h\cdot b>1$ requires $h\cdot u\ge1$. Call $h$ a contact when $h\cdot u=1$ and set $w=h\cdot(b-u)$. Replacing one copy of interval $i$ by interval $i-1$, or deleting it for $i=1$, decreases the lower sum strictly below one. The upper sum becomes at most one, including for the empty sum. Hence

$$
 w\le d_i\qquad(h_i>0). \tag{4}
$$

Any $v$ satisfying $h\cdot v\ge0$ at all contacts is feasible for small positive steps $u\mapsto u+\tau v$. Strict gaps persist. The perturbed left endpoints stay above $u_1/2$, so only finitely many constraints can matter. Those with strict slack persist by continuity.

Take $v_i=u_i(d_i-s_i)/(1+s_i)$. For a contact the weights $\lambda_i=h_i u_i$ sum to one and $w=\sum_i\lambda_i s_i$. By (4) and convexity,

$$
 h\cdot v=\sum_i\lambda_i\frac{1+d_i}{1+s_i}-1
 \ge (1+w)\sum_i\frac{\lambda_i}{1+s_i}-1\ge0.
$$

At the maximum this implies

$$
 0\ge\left.\frac{d}{d\tau}Q(u+\tau v,b)\right|_{\tau=0}
 =-\sum_i b_i v_i/u_i^2=\sum_i(s_i-d_i)=Q-b_n.
$$

This proves (1) for the original family.

## 3. Finite equality

An original family giving equality is itself a maximizer for its endpoint list. It has strict gaps, and the derivative above is zero. If $v\ne0$ the second derivative is $2\sum_i b_i v_i^2/u_i^3>0$, which is impossible. Thus

$$
 s_i=d_i,\qquad u_i=b_i/(1+b_i-b_{i-1}). \tag{5}
$$

Each index occurs in a contact, since otherwise its left endpoint could be decreased alone. As $w$ is the weighted mean of the $s_i$ on a contact, (4) and (5) imply $w=d_i$ everywhere on its support.

At $i=1$ equations (3) and (5) force $b_1=1/m$ for a positive integer $m$, with $u_1=1/(m+1)$. Suppose the first $j$ pairs have the values in (2), with $j<n$. Then $j<m$, because $b_j<1$.

One copy of interval $j$ and $m-j$ copies of interval 1 have upper sum one and lower sum $1-u_1$. Replacing the distinguished copy by interval $j+1$ forces $u_{j+1}\ge u_j+u_1$. Conversely take a contact containing $j+1$, replace one such copy by interval $j$ and add interval 1. The new upper sum is $1+w-d_{j+1}+b_1=1+b_1$. Thus $u_{j+1}\le u_j+u_1$. Now $u_{j+1}=(j+1)/(m+1)$, and (5) gives $b_{j+1}=(j+1)/m$.

For sufficiency, the intervals in (2) are strictly separated. A sum with total index $J$ lies strictly between $J/(m+1)$ and $J/m$. Obtaining one requires the impossible integer condition $m<J<m+1$. Finally $Q=n/m=B$.

## 4. Consequences

For any nonempty admissible open set,

$$
 \int_S\frac{dx}{x}+\sum_i\big(s_i-\log(1+s_i)\big)=Q(S)\le B.
$$

Each loss is positive. This yields strictness for infinitely many components. An earlier attribution of qualitative strictness appears in the [West Coast Number Theory report on problem 002:01](https://westcoastnumbertheory.org/wp-content/uploads/2018/02/wcnt-problems-2002.pdf#page=4), which credits Bleichenbacher.

For at most $n$ components, concavity gives $\int_S dx/x\le n\log(1+B/n)$, with equality precisely for (2) with exactly $n$ components. This recovers the finite-component result in [PC-MPRS-01-140](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-140).
