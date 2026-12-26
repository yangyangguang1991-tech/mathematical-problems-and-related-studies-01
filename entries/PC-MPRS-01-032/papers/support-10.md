# Carmichael counts with a growing smoothness parameter

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-032](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-032) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

For every sufficiently large length we count Carmichael numbers whose prime factors all occupy a prescribed reduced residue class. All factors may be restricted to one interval of relative width an inverse power of the logarithm. The modulus may grow as any fixed power of the logarithm of the length. A divisor weight in Hughes's comparison permits a smoothness ratio growing with the length. The resulting estimate for the count without a length restriction holds uniformly over the same type of progressions.

## Results and scope

Write $\log_j$ for the $j$-fold iterate of the natural logarithm. Let $C_R(X;m,a)$ count Carmichael numbers through $X$ with exactly $R$ distinct prime factors, all congruent to $a\bmod m$. Write $C(X;m,a)$ when the number of factors is unrestricted. The condition is on each prime, so the resulting integer is $a^R\bmod m$. Take fixed $A,B,J>0$ and set

$$
y=R/(\log R)^3,\qquad u=A\log_2 y/\log_3 y,\qquad
 Y=y^u,\qquad X_R=Y^R ,\quad \xi=(\log Y)^{-J}.
$$

**Theorem.** Uniformly as the integer $R$ tends to infinity for $1\le m\le(\log R)^B$, $(a,m)=1$,

$$
\log C_R(X_R;m,a)=\log X_R-R\log R+O_{A,B,J}(R\log_2 R). \tag{1}
$$

The same estimate holds if every prime factor must also belong to $((1-\xi)Y,Y]$. In particular the products then lie in $((1-\xi)^R X_R,X_R]$.

For every fixed $B>0$, uniformly for $1\le m\le(\log_2 X)^B$ and reduced $a$,

$$
1-\frac{\log C(X;m,a)}{\log X}
 =o_B\left(\frac{\log_4 X}{\log_3 X}\right). \tag{2}
$$

The inputs are [Hughes, Theorems 3 and 5](https://arxiv.org/pdf/2612.15815v1#page=2) and the uniform [prime character estimate of Kohlmeyer, Kruer, Howe and Huffman](https://github.com/JENW1N/erdos1057-lean/blob/fd7bc2cac0e0518406be9eb6f07b29cb5239b0e3/standalone/Challenge.lean#L354508) with their [zero-free input](https://github.com/JENW1N/erdos1057-lean/blob/fd7bc2cac0e0518406be9eb6f07b29cb5239b0e3/standalone/Challenge.lean#L354470). The accompanying notes identify their hypotheses. For $m=1$, [Granville with Claude, p. 1](https://arxiv.org/pdf/2612.25606v1#page=1) discuss the scale $\log_4 X/\log_3 X$ after stating the counting limit. The estimate (2) still falls short of Pomerance's predicted scale $\log_3 X/\log_2 X$.

## A set of shifted primes

Put $T=\log Y$. We will prove that

$$
N=\#\{p\in((1-\xi)Y,Y]:p\equiv a\bmod m,\ P^+(p-1)\le y\}
 \ge YT^{-O_{A,B,J}(1)} . \tag{3}
$$

Here $p$ is prime and $P^+(v)$ is the largest prime factor with $P^+(1)=1$. Choose an integer $C>2(A+B+J)$ and then small fixed $\eta,\delta>0$ so that $\delta<1/8$ and

$$
A_0+B+J<C(1/2-\eta),\qquad A_0=A/(1-\delta).
$$

Let $d_C(v)$ count ordered factorizations into $C$ positive integers. Set $f(v)=d_C(v)\mathbf1_{P^+(v)\le y}$ and $w=T^F$, where $F$ is sufficiently large in terms of $C,B$. Use the presieved weight

$$
\Lambda_w(n)=\prod_{q\le w}\frac{q}{q-1}\mathbf1_{q\nmid n}
$$

with the product over primes. Write $\mathcal I=((1-\xi)Y,Y]$. Subtract Hughes's comparisons at the two endpoints, with shift $-1$ at each, to obtain

$$
\sum_{\substack{p\in\mathcal I\\p\equiv a\bmod m}}(\log p) f(p-1)
 =
 \sum_{\substack{n\in\mathcal I\\n\equiv a\bmod m}}\Lambda_w(n) f(n-1)
 +O_{A,B,J}(YT^{C(1/2+\eta)-1+o(1)}).
 \tag{4}
$$

We give the uniformity details. Put $g=(a-1,m)$, $M_0=m/g$, $b=(a-1)/g$. The indicator $v\equiv a-1\bmod m$ is

$$
\frac{\mathbf1_{g\mid v}}{\varphi(M_0)}
 \sum_{\chi\bmod M_0}\overline{\chi(b)}\chi(v/g),
$$

interpreted as zero for $g\nmid v$. This includes $M_0=1$. At $q^e\parallel g$ the required local factor on $v_q(v)=j$ is zero for $j<e$ and $\chi(q^{j-e})$ otherwise. If this factor is $H(j)$, write $H=(H+\mathbf1_{\{0\}})-\mathbf1_{\{0\}}$. Both summands before subtraction have modulus at most one and equal one at zero. Expanding at every $q\mid g$ expresses the indicator as a linear combination of multiplicative functions bounded by one with total coefficient norm at most $2^{\omega(g)}=T^{o(1)}$. This follows from $\omega(g)!\le g\le T^B$. Multiplying each function by $f$ allows the majorant $d_C$ in Theorem 5. In both comparisons keep exactly the same $y,f,w$ and residue indicator. The two logarithms are asymptotic to $T$, so choosing $F$ strictly above the required lower exponent makes $w$ admissible at both endpoints. These facts prove (4).

## A lower bound in the presieved model

Let $j=\lceil u/(1-\delta)\rceil$ and $d=(u-1/2)/j$. Choose an ordered list of $j$ primes $q_i$, allowing repetitions, so that

$$
\left|\sum_{i=1}^k\frac{\log q_i}{\log y}-kd\right|\le\delta/4
 \quad(1\le k\le j).
$$

At every stage the permitted exponent interval has length $\delta/2$ and lies in $[1-2\delta,1]$ for large $y$, because $d\to1-\delta$. Mertens' theorem bounds the sum of reciprocals over that interval below by some fixed $c_\delta>0$. With $Q=\prod_i q_i$, summing over ordered lists gives

$$
y^{u-3/4}\le Q\le y^{u-1/4},\qquad
 \sum_{\rm lists}1/Q\ge c_\delta^j.
$$

Choose any $v_2,\ldots,v_C\le y^{1/(10C)}$ coprime to $m$. Write $M=Q\prod_{i=2}^C v_i$ and $V=(Y-1)/M$. Thus $y^{3/20}\ll V\le y^{3/4}$, and $(M,m)=1$ since $q_i>y^{3/4}>m$. We require $1\le v_1\le V$ with $1+Mv_1\in\mathcal I$ and $n=1+Mv_1\equiv a\bmod m$. Uniformly,

$$
\sum_{v_1}\Lambda_w(1+Mv_1)\gg \xi V/m. \tag{5}
$$

Indeed $v_1$ lies in one class modulo $m$. Each $q\le w$ with $q\nmid mM$ excludes one further class modulo $q$. Other primes in the sieve are harmless. By the Chinese remainder theorem a selection with product $d'$ has $\xi Y/(Mmd')+O(1)$ solutions. Use the lower Bonferroni sum through the first odd integer $k\ge50\log_2 w$. The full product over the selected sieve primes is at least $\prod_{q\le w}(1-1/q)\gg1/\log w$. Its difference from the truncated sum is at most

$$
\frac{(\sum_{q\le w}1/q)^{k+1}}{(k+1)!}=o(1/\log w),
$$

by Mertens' theorem and Stirling's inequality. The rounding cost before normalization is $O((1+w)^k)=y^{o(1)}=o(\xi V/(m\log w))$. Multiplying by the normalizing product proves (5).

For $Z=y^{1/(10C)}$, inclusion-exclusion and the harmonic sum give

$$
\sum_{\substack{v\le Z\\(v,m)=1}}\frac1v
 =\frac{\varphi(m)}m\left(\log Z+\gamma+\sum_{q\mid m}\frac{\log q}{q-1}\right)
 +O(2^{\omega(m)}/Z)\ge T^{1-o(1)} .
$$

Here $\gamma$ is Euler's constant. Use $m/\varphi(m)\ll1+\log(2m)$ and $\log Z=T/(10Cu)=T^{1-o(1)}$. For a fixed $n$ counted by (5) the multiset of its predecessor's prime factors exceeding $y^{3/4}$ is exactly that of the $q_i$. The list has at most $j!$ orders, and the residual $C$-tuple has at most $d_C(n-1)$ choices by multiplying its first entry by $Q$. Every such $n-1$ is $y$-smooth. Consequently the model sum in (4) is bounded below by a constant times

$$
\frac{\xi Y}{m}\frac{c_\delta^j}{j!}T^{C-1-o(1)}
 \ge Y T^{C-1-B-J-A_0-o(1)} ,
$$

since $\log(j!)=(A_0+o(1))\log T$. This dominates the comparison error.

For positive integers $k$, $\sum_{n\le x}d_k(n)\le x(1+\log x)^{k-1}$ by summing over the first $k-1$ factors. Also $d_C^2\le d_{C^2}$ pointwise. At each prime, two ordered lists of $C$ exponents with equal total are the row and column sums of a nonnegative integral $C$ by $C$ matrix. Such a matrix can be made by matching the individual units in order, and its margins recover the lists. Applying Cauchy–Schwarz, the square of the weighted prime sum on $\mathcal I$ is at most $NT^2Y(1+T)^{C^2-1}$. This proves (3). The prime estimate uses only $y\to\infty$, $Y=y^u$, $m\le T^B$. Thus for any fixed $\sigma>0$, it also supplies at least $x(\log x)^{-O_{B,J}(1)}$ primes $p$ in $((1-(\log x)^{-J})x,x]$ in each reduced class modulo $m\le(\log x)^B$ with $P^+(p-1)\le x^\sigma$. Indeed take $A=1$ and solve $x=y^{\log_2 y/\log_3 y}$ for large $y$, possible by eventual increase and continuity. Then $y=x^{o(1)}$.

## From primes to Carmichael numbers

Let $L$ be the least common multiple of the predecessors of these $N$ primes. Then $(L,m)=(a-1,m)$ because every predecessor has that gcd with $m$. Also $\log L\le\pi(y)\log Y=O(uy)=o(R)$. Use the exact-length product theorem in [PC-MPRS-01-022](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-022), included locally, with this $L,m,a,y,Y$. Indeed $u\to\infty$, $(\log Y)^2=o(y)$, $m\le Y^{1/250}$ and $N\ge Y^{1-1/250}$ eventually. With $h=\lceil12\log Y\rceil$ and $D=LY^{2h}$ one has $\log D=O(uy+(\log Y)^2)=o(R)$ and $\log D\le Y^{1/180}$. Every auxiliary prime in the progression has the required predecessor gcd. Take $r=R-h$ and target one, compatible since $a\equiv1\bmod (L,m)$. Then $12(\log D+\log Y)\le r\le N/2$ for all large $R$.

The auxiliary primes can also be taken in $\mathcal I$. In the pairing proof replace the set above $Y/2$ by all primes of the progression in $\mathcal I$. Its cardinality is asymptotic to $\xi Y/(\varphi(m)\log Y)$ by the prime number theorem with classical error for the principal term and $O(Y^{95/96}\log(Ym))$ for the averaged nonprincipal terms. Each exceptional primitive character on this new set has sum $O(Y^{95/96}(\log Y+\log D))$ by the same twists, giving mean $o(1)$. These are the only estimates needed for sampling the pairs. In bounding the number of exceptions keep the original larger interval for the second moment. The paired primes still exceed $Y/2$ and the collision estimate remains $o(1)$.

After removal of at most $4h$ primes the available set has cardinality $n\ge N-4h$. The product construction gives distinct squarefree integers with exactly $R$ prime factors, at most $Y^R$, and congruent to one modulo a common multiple of all their prime predecessors. By Korselt's criterion they are Carmichael numbers. The count is at least $\binom nr/(2D)$ for large $R$, so

$$
\log C_R(X_R;m,a)\ge r\log(n/r)-\log(2D)
 \ge R\log Y-R\log R-O_{A,B,J}(R\log_2 R).
$$

For the upper bound use squarefreeness and

$$
C_R(X_R;m,a)\le\frac{X_R}{R!}
 \left(\sum_{p\le X_R}\frac1p\right)^R .
$$

Mertens' theorem and Stirling's formula give (1).

Finally extend $G(R)=R u\log y$ to large real $R$. Elementary differentiation yields $G'/G=(1+o(1))/R$. For the largest integer $R$ with $G(R)\le\log X$ the relative difference is $O(1/R)$. Also $\log_2 X\sim\log R$, $\log_3 X\sim\log_2 y$ and $\log_4 X\sim\log_3 y$. Apply (1) with $B+1$ to cover every $m\le(\log_2 X)^B$. We obtain

$$
\limsup_{X\to\infty}\sup_{m,a}
 \frac{\log_3 X}{\log_4 X}\left(1-\frac{\log C(X;m,a)}{\log X}\right)\le 1/A.
$$

This holds separately for every fixed $A>0$, and the expression is nonnegative. This proves (2) without allowing the fixed integer $C$ in Hughes's comparison to vary with $X$.
