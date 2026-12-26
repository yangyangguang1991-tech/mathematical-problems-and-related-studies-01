# A power bound for the longest constant-height interval

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-170](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-170) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

Let $h(n)$ be the distance from 1 in the graph of [Jane Street's rosary problem](https://www.janestreet.com/numberphile/). Let $R(N)$ be the greatest length of a constant interval among $h(1),\ldots,h(N)$. [Ruget, Question 2](https://hal.science/hal-05886944v1/document#page=11) asks about unboundedness and the possible square-root scale.

The [local proof](related-178.pdf) gives two quantitative versions. For sufficiently large $N$ it gives $R(N)\ge\lfloor N^{1/23}\rfloor$ by an elementary potential. Refining the potential on residues modulo 243 gives

$$
                          R(N)\ge\lfloor N^{1/16}\rfloor.
$$

Both use the same reduction of the initial interval and the same argument for simultaneous merger. Here are the details of what the numerical certificate contributes and how to check it.

## 1. Reducing the problem to a finite drift inequality

Let $X=\log L$, where $L$ is the required length. Section 6 of the paper finds a ternary prefix of length $(6.61+o(1))X$ reducing the remaining groups to $O(X/\log^2 X)$ and their count spread to at most $(\rho+o(1))X$, where

$$
 \rho=\left(\frac{\log(3/2)}{\log 2}-\frac29\right)
                \left(6.61-\frac{1}{\log(3/2)}\right)<1.5031.
$$

Keep a leading singleton $B$ white by choosing its residue uniformly from 0 and 2. In the notation of Sections 2 and 7, the gap $d$ of another path $A$ stays fixed or decreases by one. The new state of $A$ after any decrease is a pair. Let $e=B-2^dA$ and write $P$ for the state of $A$. The needed inequality for the potential is

$$
 U_d(P,e)\ge1+\mathbb E[U_{d'}(P',e')\mid P,e,d],\qquad d>0,
 \qquad U_0=0.
$$

Here the expectation means the average over the two choices, with all other history fixed. If $U_d=cd+O(\log(2+d))$ uniformly and $U_d\ge0$, Section 9 gives a total prefix length at most $(6.61+c\rho+o(1))X$. The exponent denominator can therefore be any constant strictly above $(6.61+c\rho)\log 3$.

## 2. A bound without the finite iteration

Let $S_0=0$, $S_d=S_{d-1}+8+2v_3(d)$. Put $v=v_3(d)$, $s=v_3(e+(d\bmod2))$, with $v_3(0)=+\infty$. Take $U_d(1,e)=S_d$ and

$$
 U_d(0,e)=S_{d-1}+4+v+
 \begin{cases}
 s & s\le v,\\
 v+2 & s>v.
 \end{cases}
$$

A pair has probability at least one half of returning to a singleton. When $s=0$, a singleton has probability one half of dropping to the next lower level, with potential $S_{d-1}$. For $1\le s\le v$ either white choice decreases $s$ by one. For $s>v$ at least one choice gives $s'=v$. This verifies the displayed inequality in all four cases. Legendre's sum gives $S_d=9d+O(\log(2+d))$, hence $(6.61+9\rho)\log 3<23$.

## 3. The finite refinement

For $243\nmid d$ the initial bounds at level $d$ only use $e\bmod243$. For each residue, consider its three lifts modulo 729. For each lift, average over the two white choices before taking the maximum over lifts. Maximizing before averaging would permit the lift to depend on a digit that has yet to be chosen. The [integer program](../rechecks/potential.py) rounds each update upwards in units of $1/16384$. Since it starts with a bound that dominates its own update, monotonicity preserves this property after any finite number of iterations.

At $243\mid d$ use the elementary bound with the refined value of $S_{d-1}$ as offset. The new pair potential is then constant, so its deviations from the maximum vanish. The changes of the maxima repeat over 486 levels up to the extra valuation terms in Section 8. The [certificate](../rechecks/potential.txt) gives

$$
 c=\frac{41401526}{486\cdot16384}+\frac1{243}
   =\frac{20717147}{3981312}<5.204.
$$

Thus $(6.61+c\rho)\log 3<15.856$. This bound leaves the proposed square-root growth unresolved. The [constructed interval](../rechecks/interval.txt) illustrates the deterministic merging rule separately. It plays no role in estimating $c$.
