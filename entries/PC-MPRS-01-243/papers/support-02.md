# A sharp Dickman constant for short cycles of a single Thorp shuffle

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-243](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-243) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

Write $T_f(x_1,\ldots,x_d)=(x_2,\ldots,x_d,x_1\oplus f(x_2,\ldots,x_d))$ on $2^d$ states, with the $2^{d-1}$ values of $f$ independent fair bits. One function is drawn and kept throughout. Let $C_j$ count cycles of length $j$, $S_b=\sum_{j\le b}jC_j$, and $F$ be the standard Dickman cdf, with density $c\rho,\ c=e^{-\gamma}$. Write $d_K$ for the supremum cdf distance. Let $I_j$ count primitive binary necklaces of length $j$, so $\sum_{a\mid j}a I_a=2^j$.

**Theorem.** For every pair of integers $300\le b\le d$, the unique maximizer in $d_K(S_b/b,F)$ is $x=4/b$, at the inclusive cdf value, with positive discrepancy. Put

$$
\Omega_b=\prod_{j\le b}(1-2^{-j})^{I_j}.
$$

Then

$$
\left| d_K(S_b/b,F)-
 \left(\frac{671}{105}\Omega_b-\frac{4c}{b}\right)\right|
 \le 24d^2\,2^{-d/6}. \tag{1}
$$

The left side is zero if $2b\le d+1$. Consequently, uniformly for $d\ge b\to\infty$,

$$
d_K(S_b/b,F)=\frac{251c}{105b}-\frac{671c}{210b^2}+O(b^{-3}).
$$

For independent $C_j^*\sim\operatorname{Binomial}(I_j,2^{-j})$, the distance for $\sum_{j\le b}jC_j^*/b$ equals the expression in parentheses in (1) for every $b\ge300$, with the same maximizing site. The numerical lower threshold is sufficient and is not asserted to be optimal.

## 1. Adjacent results and the probability model

[Stark (2023), Theorem 1, p. 415](https://ajc.maths.uq.edu.au/pdf/86/ajc_v86_p414.pdf#page=2) proved the law of the independent binomial counts through $(d-1)/3$. [Long, version 2, Proposition A.1, p. 27](https://hexagonmath.org/pdf/2612.00084v2#page=27) gives joint independence through $\lfloor(d+1)/2\rfloor$. His [Corollary 10.4, p. 16](https://hexagonmath.org/pdf/2612.00084v2#page=16) concerns the different range $b/d\to\infty,\ b\le(2^d)^\alpha,\ \alpha<2/3$. We prove all cycle facts needed here directly. The coefficient comparison below uses the familiar necklace identity, also discussed in [Lagarias, Section 2.1](https://arxiv.org/pdf/1505.05745#page=7). This note makes no publication-priority claim.

For $j\le d$, a primitive necklace specifies a periodic binary string whose $j$ consecutive windows of length $d$ are distinct. Also the $j$ windows of length $d-1$, called contexts, are distinct. This is immediate when $j<d$. If $j=d$, two rotations agreeing in their first $j-1$ letters agree in the last letter by equality of letter counts. A necklace occurs precisely when at each context the feedback bit is the XOR of the preceding and following letters. The probability is $2^{-j}$. Conversely a $j$-cycle gives such a necklace by reading the successive first bits, since the entire state is the current length-$d$ window. Thus each $C_j$ is the sum of the corresponding indicators, including at $j=d$.

Two distinct necklaces of the same length $j<d$ have disjoint context sets. For lengths $r<s$ sharing a context, we must have $r+s-1>d-1$. Indeed agreement on $r+s-1$ consecutive positions implies that the $s$-periodic string and its shift by $r$ agree on $s-1$ positions and therefore on the remaining position by letter counts. This contradicts least period $s$. In particular there is independence through $2b\le d+1$.

## 2. Uniform approximation up to length d

For a finite list of zero-one variables $X_i$ with probabilities $p_i$, suppose each variable is independent of the joint family outside its dependency neighborhood. Join two indices if they are neighbors. Then the total variation from independent variables with these probabilities is at most

$$
2\sum_{\{i,j\}\ {\rm joined}}\left(p_ip_j+\mathbb E X_iX_j\right). \tag{2}
$$

To prove this, replace variables by independent copies from last to first. The cost at index $i$ is the sum, over histories of earlier indices, of the absolute signed measure $\Pr(X_i=1,\text{history})-p_i\Pr(\text{history})$. For a fixed earlier non-neighbor history the signed sum over all earlier neighbor histories is zero. Thus its absolute mass is bounded by twice that on histories with a successful earlier neighbor. The union bound gives (2).

Join necklaces with a common context. For each length pair $r\le s\le b$, the number of joined pairs is at most $2r I_r\le2^{r+1}$. Given one of the $r$ contexts on the first necklace, it determines an $s$-word up to at most two choices, since $s\le d$. In particular the total product term for these lengths is at most $2^{1-s}$, and joined pairs require $s\ge d/2$.

If both necklaces can occur and they share $h$ contexts, the joint probability is $2^{-r-s+h}$. At every common context the preceding letters differ, since equal preceding letters would give the same state in two distinct cycles. If $r<s$ and $r\le d-2$, write $y$ for the longer periodic string. A shared context beginning at position $i$ forces

$$
y_{i-1}\ne y_{i-1+r},\qquad
 y_j=y_{j+r}\quad(i\le j\le i+d-2-r).
$$

On the circle of $s$ positions these mark a mismatch followed by $d-1-r$ matches. Such starting mismatches are spaced at least $d-r$ apart. Hence $h\le s/(d-r)\le s/2$, and the joint probability sum at these lengths is at most $2^{1-s/2}\le2^{1-d/4}$.

The only remaining length pairs are $(d-1,d)$ and $(d,d)$. If $h\le3d/4$, the previous counting bound gives a joint probability sum at most $2^{1-d/4}$ for either pair. If $h>3d/4$ in the first pair, the mismatch test above with $r=d-1$ requires more than $3d/4$ cyclic neighboring transitions on the longer word. In the second pair a common context means the two length-$d$ rotations differ in just the preceding bit. The difference between total ones in the two necklaces fixes the direction of every such flip. Thus more than $3d/4$ letters on the chosen second necklace must be identical.

For either exceptional condition the number of possible rooted second words is at most $2\cdot2^d\alpha^d$ where $\alpha=2/3^{3/4}<2^{-1/6}$. For letter bias use $\sum_{k\ge3d/4}\binom dk\le4^d/3^{3d/4}$ and the two letters. For transitions the transition vector and one bit specify the word. Divide by $d$ for primitive necklaces, allow at most $2d$ partners each, and bound the joint probability by $2^{-d}$. The contribution is at most $4\alpha^d$ per exceptional length pair. Summing in (2) gives total variation at most

$$
2(2d^2 2^{-d/2}+2d^2 2^{-d/4}+8\alpha^d)\le24d^2 2^{-d/6}. \tag{3}
$$

This applies to the counts and their weighted sum by taking inverse images of events.

## 3. A bounded coefficient correction

Write $H_b=\sum_{j\le b}1/j,\ p=e^{-H_b}$. For independent indicators the pgf of the total is the pgf of the independent weighted Poisson sum with means $1/j$, multiplied by

$$
B_b(z)=\prod_{j\le b}\left[\big(1+2^{-j}(z^j-1)\big)^{I_j}
     \exp(-(z^j-1)/j)\right].
$$

Use the norm $\|H\|_R=\sum_k |[z^k]H|R^k$ with $R=6/5$. We record explicit bounds on the infinite product $B$. The first factor has norm at most $((1+R)/2)^2 e^{1+R}<e^3$. For $j\ge2$ the logarithm of the $j$-th factor has norm at most

$$
\frac{2}{j}\big((R/\sqrt2)^j+(1/\sqrt2)^j\big)
     +\frac6j(R^2/2)^j.
$$

Indeed $2^j-jI_j\le 2\cdot 2^{j/2}$ by summing proper divisors and $\|2^{-j}(z^j-1)\|_R\le0.61$. Bound logarithmic powers from degree two on by $u^2/(2(1-u))$ at this norm $u\le2(R/2)^j$. With $2/j\le1,\ 6/j\le3$, summing geometric series at $0.85,0.71,0.72$ gives less than 13. Thus

$$
\|B\|_R,\|B_b\|_R\le e^{16}<10^7,\qquad B(1)=B_b(1)=1.
$$

Also $B_b(0)=\Omega_b/p=e^{-U_b}$ where

$$
U_b=\sum_{j>b}\frac1{j2^j}\sum_{a\mid j,\ a\le b}a I_a.
$$

The identity follows by expanding $-\log(1-2^{-a})$. For $j>b$ the inner sum is at most $2\cdot2^{\lfloor j/2\rfloor}$. Thus $0<U_b\le 8\,2^{-b/2}$, and $B(0)=1$. As a formal series,

$$
B(z)=(1-z)\sum_{m\ge0} f_m z^m,\qquad
 \sum f_mz^m=\prod_{j\ge1}\left(1+\frac{z^j}{2^j-1}\right)^{I_j}.
$$

Define $g_m=f_m-1,\ s_k=\sum_{m=0}^k f_m-k=1+\sum_{m=0}^k g_m$. Since $g_m=-\sum_{j>m}[z^j]B$,

$$
\sum_{m>160}|g_m|\le 5\cdot10^7 (5/6)^{160}<10^{-4}.
$$

For $b\ge300$ the norm of the logarithmic tail after $b$ is at most $30(0.85)^b$ by the same three geometric series. It follows from $B=B_b\exp(\text{tail})$ that

$$
\left\|\frac{B_b-B}{1-z}\right\|_1
 \le\frac{\|B_b-B\|_R}{R-1}
 \le 5\cdot10^7\cdot60(0.85)^b<10^{-4}. \tag{4}
$$

Here the numerator vanishes at 1, so the first bound follows by summing absolute tails.

The [integer verifier](../rechecks/necklaces.py) and [results](../rechecks/necklaces.txt) check the first 161 terms. The first five $f_m$ are $1,2,4/3,20/21,116/105$, so $s_4=251/105$. All coefficients are nonnegative. Multiplying one finite factor at a time through degree 160 in descending degree order, with scale $10^{70}$ and directed floor and ceiling for every summand, gives valid enclosures by induction. The script checks $1\le s_k<2.386$ for $0\le k\le160,\ k\ne4$, $2.382<s_{160}<2.383$, and the sums of positive and negative parts of $g_m$ through 160 below $1.469,0.099$, respectively. With the tail just proved,

$$
1\le s_k<2.386\quad(k\ne4),\qquad
 \sum g_m^+<1.47,\quad\sum g_m^-<0.10. \tag{5}
$$

From the entry directory run `python -B rechecks/necklaces.py` with assertions enabled. No floating-point operations enter these tests.

## 4. Proving the maximizing site

For $b\ge300$, put $\delta=e^{H_b}-b/c$, so $0<\delta<0.90$. This follows from $0<H_b-\log b-\gamma<1/(2b)$ and $0.56<c<0.57$. These elementary enclosures also imply

$$
p>0.55/b,\quad \Omega_b>0.9999p,\qquad
 0<\lambda=\frac{c}{b\Omega_b}-1<0.51/b.
$$

The last inequality uses $U_b\le8\cdot2^{-b/2}$. Let $G(k)$ be the independent binomial cdf in integer units. For $0\le k\le b$, the first $k+1$ coefficients are unchanged by ignoring factors of degree above $b$ in the product defining $f_m$. Hence

$$
G(k)-F(k/b)=\Omega_b(s_k-k\lambda).
$$

Among right values the winner is $k=4$ by more than $0.004p$. Indeed $k>4$ follows from (5), and $s_k\le7/3$ for $k<4$. The winning value exceeds $2.383p$. The negative discrepancy at the left limit of $(k+1)/b$ for $0\le k<b$ is at most $\Omega_b(k+1)\lambda$.

For completeness we bound the remaining cells by comparison with the full Poisson sum. Write $P_j=[z^j]\exp(\sum_{a=1}^b z^a/a)$, and $G_P$ for its normalized cdf. Then $P_j=1$ through $b$, $P_j\le1$ throughout, and $P_j\ge\rho(j/b)$. These follow by induction from $jP_j=\sum_{a=1}^b P_{j-a}$ (negative indices zero) and the upper rectangle rule in $x\rho(x)=\int_{x-1}^x\rho(t)\,dt$. The function $\rho$ is constant on $[0,1]$ and convex on $[1,\infty)$, by $\rho'(x)=-\rho(x-1)/x$ there. The trapezoidal rule gives $\sum_{j\ge0}(P_j-\rho(j/b))\le\delta-1/2$. Thus for integers $k\ge b$,

$$
\begin{aligned}
 G_P(k)-F(k/b)&\le p\{1+\delta-1/2-\delta F(k/b)\}<0.896p,\\
 F((k+1)/b)-G_P(k)&\le p\delta.
 \end{aligned}
$$

The two bounds use respectively the upper bound $1+(b/c)F(k/b)$ and lower bound $(b/c)F((k+1)/b)$ on $\sum_{j=0}^k\rho(j/b)$.

Finally $G(k)-G_P(k)=p\lbrack z^k\rbrack (\sum P_jz^j)(B_b-1)/(1-z)$. Equations (4) and (5) bound this between $-0.101p$ and $1.471p$. Thus all remaining discrepancies in absolute value are below $2.367p$. Within a cell only the endpoint of the appropriate sign can give a supremum since $F$ is strictly increasing. The gap to every competing endpoint is greater than $0.004p$. For $d\ge b\ge300$ the bound (3) is below $0.001p$, by substitution at 300 and monotonicity of $d^3 2^{-d/6}$ thereafter. The winning endpoint is therefore unchanged for the actual shuffle. Its independent value is $(4+s_4)\Omega_b-4c/b$, which proves (1). Expanding $e^{-H_b}$ and using the exponential bound on $U_b$ proves the stated asymptotic.
