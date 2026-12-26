# Completing a prescribed unit product with a small reserve of primes

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-025](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-025) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

Given sufficiently many primes with predecessors dividing an initial modulus, we complete to any unit of an enlarged modulus. Selecting a number of reserve primes of order $\log H/(\log\log X)^2$ suffices when the initial modulus $H$ has logarithm comparable to the prescribed scale. The bound on character sums follows from an explicit zero-free input.

## Scales and assumptions

Let $X\to\infty$. Use natural logarithms and put

$$
L=\log X,\quad \ell=\log L,\quad a=\log\ell,\quad P=L/\ell^2,\quad aP\le y\le a^2P.
$$

Let $H$ be a positive integer with $\log H\le(1+o(1))y$. No smoothness restriction is imposed on $H$. Suppose a set of primes satisfying $\ell^2/2\le\log p\le2\ell^2$ and $p-1\mid H$ contains a reserve of $n_0\ge Y\exp(-O(a\ell))$ primes in $(Y/e,Y]$, where $\log Y\asymp\ell^2$. Define

$$
Q=e^{3\ell^2},\quad j=\lceil12\log Q\rceil,\quad
 c=1/1000,\quad r=\lceil3y/(c\ell^2)\rceil.
$$

Set $U=r\log Y+j\log Q$. The same estimates hold uniformly for every integer $r$ from this value through $\lceil 4y/\ell^{3/2}\rceil$ for sufficiently large $X$. In particular one may take $\lceil3y/\ell^{3/2}\rceil$. At the lower endpoint $U=O(y)$.

## From a zero-free region to the required prime sum

For clarity, a single analytic input suffices. For a primitive nonprincipal Dirichlet character $\chi$ of conductor $f$, assume

$$
L(s,\chi)\ne0\quad(\Re s>23/24). \tag{Z}
$$

This is the threshold in [Kohlmeyer, Kruer, Howe and Huffman](https://github.com/JENW1N/erdos1057-lean/blob/fd7bc2cac0e0518406be9eb6f07b29cb5239b0e3/standalone/Challenge.lean#L354470). See also the [verification report for the stronger Dirichlet zero statement](https://math.mit.edu/~drew/shortgrh/). These are external results. No local replay of a Lean kernel is claimed. The bound used below also appears in the [same source](https://github.com/JENW1N/erdos1057-lean/blob/fd7bc2cac0e0518406be9eb6f07b29cb5239b0e3/standalone/Challenge.lean#L354508). We deduce the following estimate directly from (Z).

$$
\left|\sum_{p\le x}\chi(p)\log p\right|\ll x^{95/96}\log(fx)\quad(x\ge2). \tag{P}
$$

Here the constant is absolute. In the disc centered at $2+it$ with radius $33/32$ one has $\Re s\ge31/32>23/24$. On it $|L(s,\chi)|\ll f(2+|t|)$ by partial summation, since character partial sums have modulus at most $f$. Choose the analytic logarithm agreeing at the center with its absolutely convergent Euler series. Its central value is bounded and its real part is bounded above by $O(\log(f(2+|t|)))$. The Borel–Carathéodory inequality on a concentric disc of radius strictly between $49/48$ and $33/32$, followed by Cauchy's estimate, gives the same bound for $|L'/L|$ on the disc of radius $49/48$.

Write $\Lambda$ for the von Mangoldt function. Integrating the absolutely convergent series for $-L'/L$ on the line $\Re s=2$ and moving to $\Re s=47/48$ gives

$$
\sum_{m\le x}(x-m)\Lambda(m)\chi(m)
 =\frac1{2\pi i}\int_{\Re s=47/48}
 -\frac{L'}L(s,\chi)\frac{x^{s+1}}{s(s+1)}\,ds
 \ll x^{1+47/48}\log(fx).
$$

Indeed the inverse Mellin kernel on the initial line is $(x-m)_+$ by residues, and the derivative bound makes the horizontal integrals vanish. Difference the two sums at $x$ and $x+h$, with $h=x^{95/96}$, and divide by $h$. The contribution of $x<m\le x+h$ is $O((h+1)\log(2x))$. Prime powers with exponent at least two contribute $O(\sqrt x\log^2 x)$. This proves (P).

## Theorem

Assume (Z). One can choose $j$ pairs of primes $(q_i,q_i')$ in $(Q/2,Q]$, all $2j$ primes distinct. Let $M$ be the least common multiple of $H$ and all $q_i-1,q_i'-1$. After deletion of primes dividing $M$, the reserve has $n=n_0-O(y)$ elements. Uniformly for every unit $b$ modulo $M$, the number of ways to select $r$ remaining reserve primes and one prime per pair with product $b$ modulo $M$ is

$$
(1+o(1))\frac{2^j}{\varphi(M)}\binom nr.
$$

Each product uses primes with predecessors dividing $M$ and has logarithm at most $U=o(L)$. The logarithm of the count for each target is at least $U-\log H-o(P)$, and $r=o(P)$. The estimates concern a given reserve. Its existence is a separate hypothesis in applications such as [PC-MPRS-01-025](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-025) and [PC-MPRS-01-017](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-017).

## Exceptional characters

Set $\eta=\exp(-c\ell^2)$ and $D=HQ^{2j}$. Before constructing $M$, collect the nonprincipal primitive characters of conductor at most $D$ with a sum of modulus at least $n_0\eta$ on the reserve. Denote their number by $J$. For distinct such characters, their quotient on the least common multiple of their conductors is nonprincipal, and that modulus is at most $D^2$. Partial summation in (P) and the loss of at most $O(\log D)$ primes on passing to an imprimitive character give a uniform bound

$$
O(Y^{95/96}\log(DY))=o(n_0\eta^2)
$$

on the full interval $(Y/e,Y]$. Indeed $\log\log D=O(\ell)$, $\log Y\ge\ell^2/2$ and $2c<1/192$. Rotate each reserve sum to the positive real axis, apply Cauchy–Schwarz, and enlarge the sum of squares to all primes in the interval. The diagonal and off-diagonal terms give

$$
J^2\eta^2n_0\le J\pi(Y)+o(J^2\eta^2n_0).
$$

Consequently $J\ll \pi(Y)/(n_0\eta^2)\le\exp((2c+o(1))\ell^2)$.

## Reserving the pairs

Sample the $2j$ primes independently and uniformly with replacement from $(Q/2,Q]$. For a fixed exceptional character, the expectation of $|(\chi(q)+\chi(q'))/2|^2$ is at most $1/2+o(1)$, since the prime sum estimate and the prime number theorem give $\mathbb E\chi(q)=o(1)$. Independence between pairs and Cauchy–Schwarz bound the expectation of

$$
\sum_{\chi\ {\rm exceptional}}\prod_{i=1}^j
 \left|\frac{\chi(q_i)+\chi(q_i')}2\right|
$$

by $J(1/2+o(1))^{j/2}\le\exp((2c-18\log 2+o(1))\ell^2)=o(1)$. The probability of a collision or of sampling a divisor of $H$ is $O((j^2+j\omega(H))/(\pi(Q)-\pi(Q/2)))=o(1)$, where $\omega$ counts distinct prime factors. Conditioning on neither event increases the upper bound by at most a factor $1+o(1)$. Fix a choice making the displayed sum $o(1)$.

Now form $M\le D$. The paired primes exceed every original prime for large $X$. They are units modulo $M$ since they avoid $H$ and an odd prime above $Q/2$ cannot divide an even positive integer below $Q$. Deleting primes dividing $M$ costs at most $\omega(M)\ll\log D=O(y)=o(n_0\eta)$. Every nonprincipal character $\xi$ modulo $M$ with nonexceptional primitive representative therefore has a sum of modulus at most $2n\eta$ over the remaining reserve.

## Coefficients and counts

For such a character put $z_0=r/(2n\eta)$. Since $r=o(n\eta^2)$, we have $z_0=o(1)$. Uniformly for $|z|=z_0$, summing $\log|1+w|\le\Re w+O(|w|^2)$ gives

$$
\log\left|\prod_p(1+z\xi(p))\right|\le 2n\eta z_0+O(nz_0^2)=r+o(r),
$$

where the product is over the remaining reserve. By Cauchy's estimate the coefficient of $z^r$ has modulus at most $z_0^{-r}e^{r+o(r)}$. Division by $\binom nr\ge(n/r)^r$ bounds the absolute mean of $\xi$ on the selected products by

$$
(2\eta)^r e^{r+o(r)}\le\exp(-(3+o(1))y).
$$

Even after multiplication by $\varphi(M)\le e^{(1+o(1))y}$ this tends to zero. For an exceptional primitive representative, bound the reserve mean by one and use the paired average. Distinct characters modulo $M$ induce distinct primitive representatives, agreeing with them on units. Thus the total absolute contribution of the exceptional terms is $o(1)$. The principal character contributes one. Orthogonality on the unit group gives the claimed uniform count.

Finally $j\log Q=O(\ell^4)=o(P)$, so $\log\varphi(M)\le\log H+o(P)$. Also $\log r=O(\ell)$ and $ra\ell=O(Pa^3/\sqrt\ell)=o(P)$. Hence

$$
\log\binom nr\ge r\log(n/r)\ge r\log Y-O(ra\ell+r\log r)=U-o(P).
$$

Here $U=O(Pa^2\sqrt\ell)=o(L)$. Keeping the factor $\binom nr$ is essential because $U$ can exceed $P$ by an unbounded factor.

## Order of the selection length

In a construction using $n$ reserve primes, a selection of $r$ of them and one member of each of $j$ auxiliary pairs gives at most $n^r2^j$ outcomes. Suppose $\log H\asymp y$ for the initial modulus of this theorem and $j=O(\ell^2)$. To cover every unit modulo any multiple $M$ of $H$ requires at least $\varphi(M)\ge\varphi(H)$ outcomes. The inequality $\varphi(H)\ge\sqrt{H/2}$ follows prime power by prime power, with the only possible loss at $2^1$. Since $\log n\le 2\ell^2$, necessarily $r\gg y/\ell^2$. This proves optimal order of the number selected in that model, without determining the best constant.


## Fewer reserve primes by a moment estimate

The same pairs and the same modulus work with a smaller selection length. Set
$$
   \delta=\sqrt{a/\ell},\qquad K=\left\lceil\frac{\log M}{\log Y}\right\rceil.
$$
For $s=1,2$, choose any integer $r$ in
$$
          \frac{s\log M+\delta y}{\log Y}\le r\le4y/\ell^{3/2}.       \tag{M}
$$
Use the uniform probability on the $\binom nr2^j$ choices and let $P_b$ be the probability of the unit $b$. Then
$$
  \frac1{\varphi(M)}\sum_b|\varphi(M)P_b-1|^2=o(1)\quad(s=1),
  \qquad \max_b|\varphi(M)P_b-1|=o(1)\quad(s=2).
$$
Thus the second range suffices for every target. The first gives the expected count up to relative error tending to zero for all but a vanishing proportion of targets. Neither estimate averages over the reserve.

For a character $\xi\bmod M$ put $v_\xi=|n^{-1}\sum_p\xi(p)|$ over the remaining reserve. Orthogonality and unique factorization imply
$$
 \sum_\xi v_\xi^{2K}\le
   \frac{\varphi(M) K!}{n^K}\left(1+\frac{Y^K}{M}\right)
   \le 2K!(Y/n)^K.
$$
Indeed for each ordered $K$-tuple with repetitions the product of any matching tuple lies in one residue class below or at $Y^K$. Each integer has at most $K!$ such representations. Here $M>1$ and $Y^K\ge M$. For $u_\xi=\max(v_\xi,\sqrt{r/n})$, it follows that
$$
 \sum_\xi u_\xi^{2K}\le 2K!(Y/n)^K+M(r/n)^K
                  \le\exp(O(ya/\ell)).
$$
We used $\log(Y/n)=O(a\ell)$, $\log r,\log K=O(\ell)$ and $K\ll y/\ell^2$.

Let $B_\xi$ be the mean of $\xi$ on the products of $r$ distinct remaining primes. In the coefficient argument above take radius $r/(nu_\xi)\le\sqrt{r/n}$. The linear term is at most $r$ and the quadratic contribution is $O(r)$, so
$|B_\xi|\le e^{O(r)}u_\xi^r$.
For a nonprincipal character outside the exceptional set, $u_\xi\le2\eta$ since $\log Y\ge\ell^2/2$ and $2c<1/2$. For $j'=2$ when $s=1$ and $j'=1$ when $s=2$, we have
$$
 j'r-2K\ge\delta y/\log Y-2,\qquad
 \sum_{\xi\ {\rm nonexceptional},\ \xi\ne1}|B_\xi|^{j'}
 \le e^{O(r+ya/\ell)}(2\eta)^{j'r-2K}=o(1).
$$
In this last step $r=o(\delta y)$ and $a/\ell=o(\delta)$. The paired mean has modulus at most one. For exceptional characters its absolute sum is already $o(1)$, hence so is the sum of its squared moduli. Fourier inversion for $s=2$ and Parseval for $s=1$ now give the claims. The earlier logarithmic counts with the corresponding $U$ apply in the uniform case since the same binomial estimate holds throughout (M).

When $\log H\asymp y$, these are leading constants two and one, respectively, on the scale $\log H/\log Y$, since $\log M=\log H+o(y)$. The latter constant is optimal for almost all targets. Indeed covering even half of them requires $n^r2^j\ge\varphi(M)/2$, with $\log\varphi(M)=\log M+O(\log\log M)$ by Mertens' estimate, $j=o(y)$ and $\log n\le\log Y$. We leave open the optimal constant for all targets.

The [primitive Dirichlet zero theorem](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/FormalConjectures.lean#L166-L185) in OpenAI’s solution covers all conductors, including conductor one. The exclusion of nonpositive integers leaves the open critical strip intact. See [Andrew Sutherland’s report on the external checks](https://math.mit.edu/~drew/erh/). No local replay of the external development is claimed.

## Attribution

[Granville with Claude, proof of Proposition 1.4](https://arxiv.org/pdf/2612.25606v1#page=3) uses exceptional characters and auxiliary primes. Compared with the fixed-length argument in [PC-MPRS-01-022](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-022), the present proof allows the correlation threshold to be a fixed negative power of $Y$ up to a change of exponent. The circle for Cauchy's estimate is chosen using that threshold. It does not establish the shifted-prime supply needed to invoke the result.
