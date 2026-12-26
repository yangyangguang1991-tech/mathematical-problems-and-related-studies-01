# Children in the onyx tree and parity along pairs of upward paths

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-155](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-155) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

The question comes from [Frédéric Ruget, Section 5, Conjecture 2](https://hal.science/hal-05886944v1/document#page=11). The local [paper](manuscript.pdf) gives the shortest-path rules and the definition of an onyx. All logarithms below are natural except where a base is indicated.

Let $U(x)=\lceil3x/2\rceil$. For positive integers $a<b$ set $u_j=U^j(a)$ and $v_j=U^j(b)$. Define

$$
D_{a,b}(K)=\#\{0\le j<K:u_j\not\equiv v_j\pmod 2\}.
$$

There is an absolute $c>0$ such that for sufficiently large $K$ depending on $a,b$,

$$
c\log K\log\log K\le D_{a,b}(K)\le K-c\log K\log\log K. \tag{1}
$$

Taking $b=U^s(a)$ gives lower bounds on both agreement and disagreement at any fixed positive lag $s$.

Let $B_m(N)$ be the number of children of a fixed onyx $m$ with index at most $N$. For all sufficiently large $N$ depending on $m$, with absolute $c_1>0$, we have

$$
c_1\log\log N\log\log\log N\le B_m(N)
\le\log_{3/2}N-c_1\log\log N\log\log\log N. \tag{2}
$$

This leaves open the asymptotic frequency $1/2$ in Ruget's conjecture.

## 1. Sparse errors in an integer recurrence

Let $Y_j$ be positive integers satisfying

$$
2Y_{j+1}=3Y_j+e_j,\qquad e_j\in\{-1,0,1\}.
$$

We prove that for sufficiently large $K$ depending on $Y_0$,

$$
\#\{0\le j<K:e_j\ne0\}\gg\log K\log\log K. \tag{3}
$$

Iteration gives $Y_j+1\le(Y_0+1)(3/2)^j$. Put $R=2^h$, $W=R-1$ and consider $R\le j<2R$. Take $R$ large enough that $W\ge100$, $Y_R<2^R$ and $2Y_{2R}\le\exp(W)$. The last bound uses $2\log(3/2)<1$. Write the nonzero errors as $s_i=e_{R+t_i}$ with $0\le t_1<\cdots<t_q\le W$. Then

$$
B=2^RY_{2R}=3^RY_R+\sum_{i=1}^q s_i C_i,\qquad C_i=3^{W-t_i}2^{t_i}. \tag{4}
$$

If $q=0$ then $2^R\mid Y_R$, a contradiction. For $q\ge2$ use the integer vector $x=(B,-s_1C_1,\ldots,-s_q C_q)$ of dimension $d=q+1$. The first coordinate has 2-adic valuation at least $R$. The other valuations are distinct and smaller than $R$. In each nonempty subsum the term of smallest valuation is unique. No such sum is zero. The total sum is $3^R Y_R$.

For $q=1$ use $x=(B,-2s_1C_1,s_1C_1)$ of dimension three to keep the same total. For $s_1=1$, $B\ge4C_1$. For $s_1=-1$, $B\ge2C_1$ and the only negative term is $-C_1$. Again no nonempty subsum vanishes. Label both final coordinates by $t_1$.

## 2. Using the interval theorem

We apply J.-H. Evertse and R. G. Ferretti, *A further improvement of the Quantitative Subspace Theorem*, Annals of Mathematics 177 (2013). See [conditions (2.4)--(2.10) and the twisted height](https://annals.math.princeton.edu/wp-content/uploads/annals-v177-n2-p04-p.pdf#page=7), [Theorem 2.3](https://annals.math.princeton.edu/wp-content/uploads/annals-v177-n2-p04-p.pdf#page=10) and [Lemma 15.3](https://annals.math.princeton.edu/wp-content/uploads/annals-v177-n2-p04-p.pdf#page=55). The field is $\mathbb Q$ and $|p|_p=p^{-1}$.

At 3 use $X_1+\cdots+X_d,X_2,\ldots,X_d$. Elsewhere use the coordinate forms. All the local bases have determinant one and all nonzero maximal minors of the combined list are units. Thus $\Delta_{\mathcal L}=H_{\mathcal L}=1$. There are $d+1$ distinct forms. By Lemma 15.3 the exceptional subspace is defined by vanishing sums over nonempty disjoint subsets of coordinates. It is proper, so at least one sum must vanish on it. Our vector lies outside it for every choice of admissible weights.

Set $\eta=1/(100d)$ and for each coordinate after the first put $z_i=\eta\lfloor t_i/(W\eta)\rfloor$ using its label. The preliminary weights $\alpha_{iv}$ are given below, with zero weights at all other places.

| Place | First form | Remaining forms |
|---|---|---|
| $\infty$ | $1+\log2$ | $\log3-z_i\log(3/2)$ |
| $2$ | $-\log2$ | $-z_i\log2$ |
| $3$ | $-\log3$ | $-(1-z_i-\eta)\log3$ |

When $q=1$ increase the archimedean weight of the doubled coordinate by $1/100$ to cover $(\log 2)/W$. Then $\log |L_i^{(v)}(x)|_v\le W\alpha_{iv}$. Indeed $B\le 2^W e^W$ and the sum of the coordinates is divisible by $3^R$. On the other coordinates use $z_i\le t_i/W<z_i+\eta$. Before the possible correction, each such coordinate contributes $\eta\log3$ to the sum. Hence

$$
\sum_{i,v}\alpha_{iv}\le1-\log3+(d-1)\eta\log3+1/100<-1/20.
$$

With $\bar\alpha_v$ the mean at place $v$ put

$$
c_{iv}=(\alpha_{iv}-\bar\alpha_v)/12,\qquad Q=\exp(12W),\qquad \delta=1/(240d).
$$

The weights at each place sum to zero. At each of the three relevant places the preliminary range is less than three, so $\sum_v\max_i c_{iv}\le9/12<1$. Thus

$$
H_{\mathcal L,c,Q}(x)
=\prod_v\max_i\bigl(|L_i^{(v)}(x)|_v Q^{-c_{iv}}\bigr)
\le\exp\bigl(W\sum_v\bar\alpha_v\bigr)\le Q^{-\delta}.
$$

Use $d+2$ as the bound for the number of forms in Theorem 2.3. For each fixed weight tuple the admissible $Q$ above the initial range $[1,d^{1/\delta})$ are covered by at most

$$
O\bigl(2^{2d}d^{10}\delta^{-2}\log(3\delta^{-1}(d+2))\bigr)=\exp(O(d))
$$

intervals $[Q_i,Q_i^\omega)$ with $\omega=\delta^{-1}\log(3(d+2))$. Only the number and logarithmic lengths of the intervals are needed.

## 3. Counting dyadic intervals

The labels are nondecreasing. The rounded labels form a multiset of size $d-1$ on $100d+1$ levels, so there are at most $\binom{101d}{d-1}\le2^{101d}$ choices. Signs are in the vector and do not change the weights. The successive values of $\log Q=12(2^h-1)$ have ratio greater than two. Each covering interval therefore contains at most $1+\log_2\omega$ such indices $h$, and the initial range accounts for $O(\log(2d))$ more. For any fixed $q$ the number of sufficiently late dyadic intervals with exactly $q$ nonzero errors is consequently at most $\exp(C(q+1))$ for some absolute $C$.

Let $J=\lfloor\log_2 K\rfloor$. Among $0\le h<J$ the intervals containing at most $c_0\log J$ nonzero errors number $O_{Y_0}(1)+O(J^{1/2})$ for sufficiently small absolute $c_0>0$, by summing the geometric bound. At least $J/2$ disjoint intervals each contribute at least $c_0\log J$ errors for large $J$. This proves (3).

## 4. From the recurrence to children in the onyx tree

Write $\epsilon(x)=x\bmod2\in\{0,1\}$, so $2U(x)=3x+\epsilon(x)$. The sequence $Y_j=v_j-u_j$ is positive and its error is $\epsilon(v_j)-\epsilon(u_j)$. This is nonzero exactly when the parities differ. For $Y_j=v_j+u_j+1$ the error is $\epsilon(v_j)+\epsilon(u_j)-1$, nonzero exactly when they agree. Applying (3) twice gives (1).

Take $a=3m-2$ and $b=U(a)$. By [Ruget, Lemma 4](https://hal.science/hal-05886944v1/document#page=9) and [Theorem 2](https://hal.science/hal-05886944v1/document#page=10), a candidate $k=U^{j+1}(a)$ descends to a black bead exactly when $U^j(a)$ and $U^{j+1}(a)$ have different parities. For this fixed parent all but finitely many such candidates give distinct children. Every child arises on this chain. The index cutoff is $\lfloor k/2\rfloor\le3N-2$. Since $a(3/2)^j\le U^j(a)<(a+1)(3/2)^j$, this amounts to the first $\log_{3/2}N+O_m(1)$ indices. Substituting (1) and reducing the absolute constant proves (2).
