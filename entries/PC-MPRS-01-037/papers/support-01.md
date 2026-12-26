# Carmichael numbers with prescribed progressions for the factors and the product

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-037](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-037) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

We give an effective local test for the existence of Carmichael numbers with all prime factors in one reduced progression and the product in a second, possibly nonreduced progression. The test is necessary at every length and sufficient at every sufficiently large length. We derive counting bounds, including for the class three modulo eight at arbitrary powers of two.

## 1. Two progressions

Fix positive integers $d,M$ and integers $a,c$ with $(a,d)=1$. The conditions at length $R$ are

$$
p\mid N\quad\Longrightarrow\quad p\equiv a\bmod d,\qquad
 N\equiv c\bmod M,\qquad \omega(N)=R, \tag{1}
$$

where $N$ is Carmichael and $p$ denotes a prime. The product must satisfy $N\equiv a^R\bmod d$. First check $a^R\equiv c\bmod(d,M)$. If this fails, there is no solution. Otherwise let $b\bmod m$, $m=\operatorname{lcm}(d,M)$, be the combined class. Put

$$
B=(b,m),\qquad r=R-\omega(B).
$$

Use Carmichael's function with $\lambda(1)=1$. For large enough $R$ one has $r\ge2$. The necessary tests below hold even at shorter lengths, with $r\ge0$ required.

**Forced primes.** Require $B$ odd and squarefree, every $p\mid B$ congruent to $a\bmod d$, and

$$
(m,\lambda(B))\mid b-1. \tag{2}
$$

**Free primes.** For every $q^e\parallel m$ set $h=v_q(d)$, $f=v_q(B)$ and $j=\min(e,v_q(b-1))$ with $v_q(0)=\infty$. The test at $q$ is empty if $e=f$, if $j=e$, or if $h>0$ and $a\not\equiv1\bmod q^h$. In all remaining cases $j\ge h$, $e-f\ge j+1$. Consider

$$
G_q=\{x\in(\mathbb Z/q^{j+1}\mathbb Z)^\times:x\equiv1\bmod q^h\}.
$$

If $|G_q|=2$, let $z_q$ denote the nonidentity element and require

$$
b/B\equiv z_q^r\bmod q^{j+1}. \tag{3}
$$

For $h=0$ the possibilities of order two are the unit groups modulo three and four. For $h>0$ the order is $q^{j+1-h}$, so order two occurs only at $q=2$, $j=h$, with $z_q=1+2^h$. No group of order one arises, since $q=2$, $h=j=0$ would contradict oddness of $b$ at an even modulus.

**Theorem.** These tests are sufficient for all sufficiently large $R$, uniformly for $m\le(\log R)^K$ with any fixed $K>0$. For every fixed $t>1$, if the tests pass, the count $C_R$ through $R^{tR}$ satisfies

$$
\log C_R=(t-1)R\log R+O_{K,t}(R\log\log R). \tag{4}
$$

The same estimate holds if every prime divisor outside $B$ must exceed $R^t/4$. In particular one can avoid any fixed finite set outside $B$.

For fixed data the tests on $R$ other than $r\ge0$ are periodic with period dividing $\operatorname{lcm}(2,\operatorname{ord}_d(a))$, taking order one modulo one. Thus testing a full period decides whether there is a solution of any length. If there is one, every sufficiently large length in its permitted class works. This does not give infinitude at an individual fixed length.

## 2. Proof

Korselt's criterion gives oddness, squarefreeness and $p-1\mid N-1$ for every factor $p$. The primes in $B$ are precisely those dividing both $m$ and $N$, proving (2). Every other prime is a unit modulo $m$. Its class $u$ must satisfy

$$
u\equiv a\bmod d,\qquad (u-1,m)\mid b-1. \tag{5}
$$

At $q^e\parallel m$ the second restriction means avoiding one modulo $q^{j+1}$ if $j<e$. The desired free product is $b/B$ modulo $q^{e-f}$. If $f=1$ then $h=0$ and $j=0$, so $e-f\ge j+1$ unless $e=f$. If $h>0$ then $f=0$, and $b/B\equiv a^r\bmod q^h$ since each forced prime has the prescribed class. Thus when $a\equiv1\bmod q^h$ we have $j\ge h$ and $b/B\equiv1\bmod q^h$. In the remaining nonempty tests every free class must reduce to a nonidentity element of $G_q$. Order two forces (3).

We prove a stronger finite assertion. If the tests pass and $r\ge2$, any $r-2$ unit classes satisfying (5) can be followed by two more so that the free product equals $b/B$ modulo $m/B$. At $e=f=1$ there is no product condition. Here $q$ is odd and we can avoid one modulo $q$. When $j=e$ or $a\not\equiv1\bmod q^h$, every permitted lift of the prescribed class works individually. In the latter case $v_q(a-1)<h$ and $j\ge v_q(a-1)$ by $b\equiv a^R\bmod q^h$. The product can be corrected by the last lift since the target is already right modulo $q^h$.

For the other cases divide the target by the prefix and reduce to $G_q$. When this group has at least three elements, any $v\in G_q$ equals $x(x^{-1}v)$ with $x$ outside $\{1,v\}$, so both factors avoid one. For order two the two final factors must both be $z_q$ and (3) makes the remaining target one. Lift the first correction arbitrarily, solve for the other modulo $q^{e-f}$ and then lift to $q^e$. The restriction modulo $q^{j+1}$ persists. This also proves that individual choices satisfying (5) exist at every coordinate. Apply the Chinese remainder theorem position by position.

Let $R_u$ be the resulting free counts. Then $B\prod u^{R_u}\equiv b\bmod m$. By (2) and (5) this product is one modulo the least common multiple of $(m,\lambda(B))$ and the occupied $(u-1,m)$. This is exactly (Q) of [PC-MPRS-01-032](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-032). Its proof, including the exact-length product theorem of [PC-MPRS-01-022](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-022), is in the local supplement. The lower construction takes core primes in $(R^t/4,R^t/2]$ and completes with primes larger than $R^t$. Its unrestricted upper estimate applies after dropping both residue conditions. This proves (4).

## 3. Counting with the length unrestricted

Write $C(X)$ for the count in (1) through $X$ without fixing $R$. For fixed compatible data,

$$
1-\frac{\log C(X)}{\log X}
 =o\left(\frac{\log_4 X}{\log_3 X}\right), \tag{6}
$$

where $\log_i$ denotes the $i$th iterate. We may again exclude any fixed finite set of free primes. To see this take any fixed $A>0$ in estimate (G) of the quota proof with $K=J=1$. Take the largest length $R$ in one feasible periodic class with $Y^R\le X$, where

$$
y=R/(\log R)^5,\qquad Y=y^{A\log_2 y/\log_3 y}.
$$

The derivative of $\log(R\log Y)$ is $(1+o(1))/R$ for the real extension. The bounded period step therefore costs $O((\log X)/R)$ in the logarithm. Formula (G) gives $\log C(X)\ge R\log Y-R\log R-O_A(R\log_2 R)$ with all free primes above $Y/2$. Since $\log R\sim\log_2 X$, the limsup in (6) after division by $\log_4 X/\log_3 X$ is at most $1/A$. Let $A\to\infty$ after the limsup.

## 4. The class three modulo eight

Require $d=8$, $a=3$. Write the product modulus as $2^v M_0$ with $M_0$ odd, and prescribe $N\equiv c\bmod 2^v M_0$. At length $R$ write $\tau=1$ for even $R$ and $\tau=3$ for odd $R$. Set $g=(c,M_0)$. The tests become the following.

**(i)** $c\equiv\tau\bmod2^{\min(v,3)}$.

**(ii)** The integer $g$ is squarefree, every prime divisor is three modulo eight, and $(M_0,\lambda(g))\mid c-1$.

**(iii)** If $3\mid M_0$ and $c\equiv2\bmod3$, then $\tau=3$.

**(iv)** If $9\mid M_0$ and $3\mid g$, then $(c\bmod9,\tau)$ is either $(3,3)$ or $(6,1)$.

These conditions handle arbitrary $v$, including $v>3$. Indeed at two the condition modulo eight fixes $v_2(p-1)=1$ for every prime. Thus the only check at two is compatibility of the product modulo $2^{\min(v,3)}$. Higher bits can be changed on the last free prime. Condition (ii) implies $(g,\lambda(g))=1$ since any common prime would divide both $c$ and $c-1$. At odd primes only the order-two case at three in (3) needs interpretation. If $c\equiv2\bmod3$ and $3\mid M_0$, no forced prime is one modulo three by (ii), and all $R$ factors must be minus one there. When $9\mid M_0$ and $3\mid g$, the corresponding relation is $N/3\equiv(-1)^{R-1}\bmod3$. These are exactly (iii) and (iv). When $3$ divides $M_0$ just once and divides $g$, the quotient has no restriction at three.

For example, $N\equiv0\bmod3$ allows both parities, whereas $N\equiv3\bmod9$ requires odd length. Both $N\equiv3$ and $N\equiv11\bmod16$ occur at every sufficiently large odd length. These examples also illustrate why a restriction on each prime should be separated from a restriction on their product.

Write $N-1=2^s u$ with $u$ odd. Every $(p-1)/2$ is an odd divisor of $u$ and $(2/p)=-1$, so $2^u\equiv-1\bmod N$ by Euler's criterion and squarefreeness. The congruence at exponent $(N-1)/2$ has negative sign when $\tau=3$ and positive sign when $\tau=1$. In particular the solutions divisible by three belong to [A376255](https://oeis.org/A376255). The negative branch belongs to [A294912](https://oeis.org/A294912) as explained in [PC-MPRS-01-028](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-028).

## 5. Relation to other results

For the product alone the classification and quantitative lower bound appear in [D. Larsen, pp. 5–6](https://arxiv.org/pdf/2504.09056v2#page=5). With no restriction on the individual primes our fixed-length test specializes to [PC-MPRS-01-035](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-035). For reduced product classes see also [Pomerance, Theorem 1](https://math.colgate.edu/~integers/graham19/graham19.pdf#page=2). Our completion proof takes the character bound of Kohlmeyer, Kruer, Howe and Huffman and [Hughes, Theorems 3 and 5](https://arxiv.org/pdf/2612.15815v1#page=2) as external inputs. The included proofs specify the estimates and parameter ranges used. The separate character moment and the auxiliary product construction included for comparison are unnecessary for (1)–(6).
