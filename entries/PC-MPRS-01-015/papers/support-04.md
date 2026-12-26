# Distribution of divisors of a fixed length with overlapping moduli

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-015](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-015) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

When the modulus and a divisor share prime factors, equidistribution among units requires conditioning. We identify a normalization issue and two further difficulties in the published estimates, then give a replacement distribution with an explicit error and an upper bound for character values.

## The role of the shared factors

In [Larsen and Wright, Proposition 2, pp. 5–6](https://math.colgate.edu/~integers/aap15/aap15.pdf#page=5), let $Q$ be the primes of the squarefree $L$, $s=|Q|$, and $D$ the divisors of $L$ made of exactly $w$ primes. Put

$$
P_I=\prod_{q\in I}q,\qquad J_p=\{q\in Q:p\mid q-1\},\qquad L(p)=P_{J_p}.
$$

The displays discussed here are (1) and (3) on [p. 6](https://math.colgate.edu/~integers/aap15/aap15.pdf#page=6). The [preprint](https://arxiv.org/pdf/2510.16632#page=5) also uses $|D|$ in (1). The [journal deposit](https://zenodo.org/records/23018145) identifies the published article. We discuss the printed estimates. We make no claim of an author-confirmed correction.

### The proposed parameters.

The example before Proposition 2 takes $y_2=y^\theta$, $y_3=y^{\theta(1+\iota)}$ with $\iota=1/1000$. Definition 2 requires two successive logarithmic ratios, from $y_2$ to $w$ and from $w$ to $y_3$, each at least $1+\iota$. Their product would be at least $(1+\iota)^2$, while $\log y_3/\log y_2=1+\iota$. No intermediate choice of $w$ fixes that example. We next allow any parameters with the stated spacing and treat the distribution claims separately.

### The mass in (1).

Since $q-1$ is squarefree, every $q>3$ belongs to some $J_p$ with $p$ odd. There are $O(y_2)$ such nonempty sets and $s\ge y_4\to\infty$. Some odd $p$ therefore has $j=|J_p|\gg s/y_2$. For a uniformly chosen $d\in D$,

$$
\Pr((d,L(p))=1)=\frac{\binom{s-j}w}{\binom sw}
 \le(1-j/s)^w\le e^{-wj/s}=o(1),
$$

where the numerator is zero for $s-j<w$. Indeed $w/y_2\to\infty$ by the spacing condition. Thus the least populated unit class has mass $o(1)/\varphi(L(p))$, contradicting (1) as an estimate for every allowed class and odd $p$. A reading with $p$ fixed independently of the parameters is vacuous eventually because the allowed odd $p$ are at least $y_3\to\infty$.

### The identity coset in (3).

Take the setting of (2) on the same page, $\sum_{q\in Q}1/q=o(1)$. Choose $q\in Q$ and an odd prime $p\mid q-1$, possible for all large parameters. The kernel of a character of order $p$ on the $q$ coordinate is a proper subgroup of odd index in the unit group modulo $L$. A fraction $w/s$ of the divisors contain $q$. For each of these, $1+dk$ belongs to that kernel whenever it is a unit. For $k$ uniform among units modulo $L$, failure has probability at most $\sum_{r\in Q}1/(r-1)=o(1)$. Thus for some unit $k$ the kernel receives a fraction at least $(1-o(1))w/s$. The same conclusion holds with $1\le k\le x$ in the range of [Section 4](https://math.colgate.edu/~integers/aap15/aap15.pdf#page=7). Even before conditioning on $k$ being a unit the probability that $k(1+dk)$ is a nonunit is at most $2\sum_{r\in Q}1/r+O(s/x)=o(1)$, since $s\le y_5$ and $x/y_5\to\infty$ there.

For $h$ independent draws with replacement the probability of landing in this one coset every time is at least $((1-o(1))w/s)^h$. But $s\ll y_1 y_2$ by summing the bounds on $|J_p|$ and $w/y_2\to\infty$. Consequently $w/s\gg1/y_1$, whereas $\log y_3/\log y_1$ is bounded away from one on the high side. This contradicts the proposed bound $y_3^{-h(1-o(1))}$, also for the number of draws in (3). In fact independence gives the exact power of the one-draw probability without grouping draws by the number of different outcomes.

These points affect the use of the cited estimates. The conclusion of [Theorem 1](https://math.colgate.edu/~integers/aap15/aap15.pdf#page=1) on existence at every sufficiently large length has a separate derivation in [PC-MPRS-01-027](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-027). It uses only bounds for nonidentity character values.

## A conditional distribution

Take $Q$ from the selection theorem of [PC-MPRS-01-042](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-042), included locally. Bounded deletions are permitted before defining $s,L,D$. Use the parameters $y,\sigma$ there and set

$$
H=\lfloor y^\sigma\rfloor,\qquad r=\min(w,s-w),\qquad
 r/(H^2\log y)\longrightarrow\infty .
$$

Fix $I\subseteq Q$, $|I|\le H$ and $A\subseteq I$. For $d$ uniform in $D$ put $A(d)=\{q\in I:q\nmid d\}$. Uniformly for every unit $b\bmod P_A$ the joint law is

$$
\Pr(A(d)=A,\ d\equiv b\bmod P_A)
 =\frac{\binom{s-|I|}{w-|I|+|A|}}{\binom sw}
 \frac{1+O(\Delta)}{\varphi(P_A)},\qquad
 \Delta=\exp(-c r/H) . \tag{4}
$$

The constant $c>0$ depends only on the fixed selection parameters. Modulus one means a single class.

The binomial ratio is the exact probability of the specified pattern. Conditional on the pattern, strip the fixed factor $P_{I\setminus A}$. Choose $t=w-|I|+|A|$ of $n=s-|I|$ remaining primes uniformly, equivalently by independent sampling with probability $u=t/n$ conditioned on the total being $t$. The conditioning event is a mode and has probability at least $1/(n+1)$. Up to a phase from the fixed factor, the unnormalized expectation of any nonprincipal character $\xi\bmod P_A$ on this event is

$$
[z^t]\prod_{q\notin I,\ q\in Q}(1-u+uz\xi(q)).
$$

On the unit circle each factor has absolute value at most $\exp(-u(1-u)(1-\Re(z\xi(q))))$. The sum in the selection theorem is $\gg s/H$ even after removing $I$, since $2H=o(s/H)$. Now $u(1-u)\gg r/s$, so the coefficient is at most $\exp(-c' r/H)$ in absolute value. Orthogonality and conditioning lose at most $(s+1)y^H$ in relative error. This is absorbed on reducing $c'$, by the assumed growth of $r$. This proves (4), which also describes all residues modulo $P_I$ since the other coordinates are zero.

## The atom at the identity

Let $k$ be a unit modulo $L$, $\chi$ a character of odd prime order $p$ modulo $L$, extended by zero on nonunits. Let $I$ consist of its nontrivial coordinates. Then $I\subseteq J_p$, hence $|I|\le H$. For every $z^p=1$,

$$
\Pr(\chi(1+kd)=z)
 \le\frac{1+O(\Delta)}p+
 \mathbf1_{z=1}\frac{\binom{s-|I|}{w-|I|}}{\binom sw}.
$$

Indeed for $A=\varnothing$ all active coordinates have value one. For any other pattern fix the residues at all but one missing active coordinate $q$. As $d\bmod q$ runs through the units, $1+kd$ runs through the field except one. Each prescribed nonzero value of the coordinate character has at most $(q-1)/p$ preimages. Ignoring possible nonunits outside $I$ gives an upper bound. Apply (4) and sum the patterns. The last binomial ratio is at most $(w/s)^{|I|}$. For the extra condition of membership in the square subgroup, see [PC-MPRS-01-021](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-021).
