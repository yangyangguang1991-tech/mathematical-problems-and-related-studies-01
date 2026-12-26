# Compatible products of an exact number of primes

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-047](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-047) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

We use disjoint pairs of primes to control exceptional characters and estimate a coefficient to control sampling without replacement. A single collection of pairs works simultaneously for every compatible unit target and every length in the stated interval, including lengths close to the two endpoints. The modulus of the prescribed progression may grow as a small power of the prime cutoff.

## Theorem

Let $y\to\infty$, $Y\ge y^{200}$ and $(\log Y)^2=o(y)$. Allow an integer $1\le m\le Y^{1/250}$ and a residue $a$ with $(a,m)=1$. Let $L$ be a positive integer whose prime factors are at most $y$. Set

$$
D_0=(L,m),\qquad h=\lceil12\log Y\rceil,\qquad D=LY^{2h}.
$$

Assume that $\log D\le Y^{1/180}$. Let $\mathcal A$ denote the primes $p\in(\sqrt Y,Y]$ with $p\equiv a\bmod m$ and $\mathcal Q$ those in $\mathcal A$ above $Y/2$. Suppose that $(q-1,m)\mid D_0$ for every $q\in\mathcal Q$, and that $\mathcal P\subseteq\mathcal A$ consists of $N\ge Y^{1-1/250}$ primes with $p-1\mid L$.

Assume the prime sum estimate in the next section. Then there exist $h$ pairs $(q_i,q_i')$ of primes in $\mathcal Q$, all $2h$ primes distinct, with the following property. Write

$$
L'=\operatorname{lcm}(L,q_i-1,q_i'-1:1\le i\le h),
$$

$$
G=(\mathbb Z/L'\mathbb Z)^\times,\qquad K=\ker\big(G\longrightarrow(\mathbb Z/D_0\mathbb Z)^\times\big).
$$

Remove from $\mathcal P$ the paired primes and any prime dividing $L'$. The remaining set $\mathcal P'$ has size $n\ge N-4h$. Uniformly for integers $r$ and targets $b\in G$ satisfying

$$
\min(r,n-r)\ge 15000\,\frac{\log D+\log Y}{\log Y},\qquad b\equiv a^{r+h}\pmod{D_0},
$$

the number of ways to select an $r$-element subset of $\mathcal P'$ and one prime from each pair with overall product $b$ modulo $L'$ is

$$
(1+o(1))\frac{2^h}{|K|}\binom nr.
$$

In particular the range contains $12(\log D+\log Y)\le r\le N/2$ for all sufficiently large $Y$. Incompatible targets have count zero. The compatibility condition is vacuous for $D_0=1$.

## The analytic input and exceptional characters

We use the bound

$$
\left|\sum_{p\le x}\chi(p)\log p\right|\ll x^{95/96}\log(fx)\qquad(x\ge2)
$$

for nonprincipal primitive Dirichlet characters of conductor $f$, with an absolute implied constant. See [Kohlmeyer, Kruer, Howe and Huffman, the zero-free result](https://github.com/JENW1N/erdos1057-lean/blob/fd7bc2cac0e0518406be9eb6f07b29cb5239b0e3/standalone/Challenge.lean#L354470) and [its prime sum consequence](https://github.com/JENW1N/erdos1057-lean/blob/fd7bc2cac0e0518406be9eb6f07b29cb5239b0e3/standalone/Challenge.lean#L354508). These are external inputs. Partial summation removes the logarithmic weight. For an imprimitive character modulo $d$, returning to the inducing character changes the unweighted sum by at most the number of prime divisors of $d$. Set $\eta=Y^{-1/5000}$. A nonprincipal character modulo $d\le mD^2$ has sum

$$
O(Y^{95/96}(\log Y+\log D))=o(N\eta^2)
$$

on any interval of primes up to $Y$, since $95/96+1/180+1/250+2/5000<1$. If the conductor of a character modulo $d\le D^2$ does not divide $m$, then no twist by a character modulo $m$ is principal. Orthogonality therefore gives the same bound on $\mathcal A$ and $\mathcal Q$.

Let $\mathcal X$ consist of all primitive characters $\chi$ with $f\le D$, $f\nmid m$ and

$$
\left|\sum_{p\in\mathcal P}\chi(p)\right|\ge N\eta.
$$

Group them according to whether the conductor of their quotient divides $m$. More precisely, lift all characters to a common multiple of their conductors and $m$. Two lifts are equivalent when their quotient comes from a character modulo $m$. Each class contains at most $\varphi(m)$ characters by uniqueness of primitive inducing characters. For a pairwise estimate one takes the quotient at the least common multiple of just the two conductors, at most $D^2$. This avoids introducing the extra primes of the common modulus into the sums.

Choose one representative $\chi_j$ from each of the $J$ classes, and phases $c_j$ of modulus one making $c_j\sum_{p\in\mathcal P}\chi_j(p)$ real and positive. By Cauchy–Schwarz and the uniform bounds for quotients of inequivalent characters,

$$
J^2N\eta^2\le\sum_{p\in\mathcal A}\left|\sum_{j=1}^J c_j\chi_j(p)\right|^2
 \le J|\mathcal A|+o(J^2N\eta^2).
$$

For $J>0$ absorb the error and divide by $JN$. Together with the empty case this gives $|\mathcal X|\ll \varphi(m)|\mathcal A|/(N\eta^2)\le Y^{2/250+2/5000}$. This estimate uses the analytic input on $\mathcal A$ only. No cancellation on the arbitrary subset $\mathcal P$ is assumed.

## Choosing the reserve before enlarging the modulus

Draw $2h$ primes from $\mathcal Q$ independently and uniformly with replacement. Pair consecutive draws. For each $\chi\in\mathcal X$ a single pair satisfies

$$
\mathbb E\left|\frac{\chi(q)+\chi(q')}2\right|^2
 \le\frac12+\frac12\left|\frac{\sum_{q\in\mathcal Q}\chi(q)}{|\mathcal Q|}\right|^2
 =\frac12+o(1).
$$

Indeed $|\mathcal Q|\sim Y/(2\varphi(m)\log Y)$ uniformly. In character orthogonality the principal character gives this main term by the ordinary prime number theorem. The remaining terms after averaging contribute $O(Y^{95/96}\log(Ym))$, which is smaller even at the upper limit for $m$. The same argument gives $N\le|\mathcal A|\ll|\mathcal Q|$. A character is taken to vanish at nonunits. Independence and Cauchy–Schwarz give

$$
\mathbb E\sum_{\chi\in\mathcal X}
 \prod_{i=1}^h\left|\frac{\chi(q_i)+\chi(q_i')}2\right|
 \ll Y^{2/250+2/5000}(1/2+o(1))^{h/2}=o(1).
$$

The collision probability is $O(h^2/|\mathcal Q|)=o(1)$. The conditional expectation given no collision is bounded by the last expectation divided by the probability of no collision. Fix distinct pairs making the displayed sum $o(1)$.

Now construct $L'$. It is at most $D$, and $(L',m)=D_0$ by the gcd hypothesis on $\mathcal Q$. Every paired prime is a unit modulo $L'$. Indeed, it exceeds $y$, and no prime above $Y/2$ can divide an even positive integer below $Y$ for sufficiently large $Y$. Each of the $2h$ new factors in the least common multiple has at most one prime factor above $\sqrt Y$. The old modulus has none, so at most $4h$ primes are removed.

## Fixed-size sampling

Let $\xi$ be a character of $G$ nontrivial on $K$. The conductor $f$ of its inducing primitive character $\chi$ divides $L'$ but cannot divide $m$, since otherwise $f\mid D_0$. If $\chi\notin\mathcal X$, then

$$
\left|\sum_{p\in\mathcal P'}\xi(p)\right|\le N\eta+4h\le2n\eta
$$

for large $Y$. Write $k=\min(r,n-r)$. A complementary subset changes the expected character value to its complex conjugate times a unit complex number. Its modulus is unchanged. Write $A_\xi$ for the character mean on uniform $r$-subsets. Then

$$
|A_\xi|=\binom nk^{-1}\left|[z^k]\prod_{p\in\mathcal P'}(1+z\xi(p))\right|.
$$

If $k\le n\eta^2$, take $|z|=k/(2n\eta)\le\eta/2$. Since $\log|1+w|\le\Re w+O(|w|^2)$ on $|w|\le1/2$, the logarithm of the modulus of the product is at most $k+O(n|z|^2)=O(k)$. Cauchy's coefficient inequality and $\binom nk\ge(n/k)^k$ give

$$
|A_\xi|\le (2\eta)^k e^{O(k)}\le \exp(-k\log Y/6000)
$$

for large $Y$. Thus $D|A_\xi|=o(1)$ uniformly by the assumed lower bound on $k$.

For $k>n\eta^2$ put $v=k/n\le1/2$. Independent sampling with probability $v$, conditioned on selecting exactly $k$ primes, gives a uniform subset. Hence

$$
|A_\xi|=
 \frac{\left|[z^k]\prod_{p\in\mathcal P'}(1-v+vz\xi(p))\right|}
 {\binom nk v^k(1-v)^{n-k}}.
$$

The denominator is the modal probability of a binomial variable of mean $k$, hence at least $1/(n+1)$. On $|z|=1$, the sum of $1-\Re(z\xi(p))$ is at least $n/2$. As $|1-v+vw|^2=1-2v(1-v)(1-\Re w)$ for $|w|=1$, the modulus of the product is at most $\exp(-nv(1-v)/2)\le e^{-k/4}$. Thus

$$
D|A_\xi|\le D(n+1)e^{-k/4}=o(1),
$$

since $n\eta^2\gg Y^{1-1/250-2/5000}$ and $\log D\le Y^{1/180}$. In both ranges the sum of $|A_\xi|$ over all nonexceptional characters nontrivial on $K$ is $o(1)$.

Independently choosing one element of each pair with equal probability gives the second factor

$$
B_\xi=\prod_{i=1}^h\frac{\xi(q_i)+\xi(q_i')}2.
$$

For exceptional characters use $|A_\xi|\le1$. Once $L'$ is fixed, distinct characters modulo $L'$ have distinct inducing primitive characters. Each agrees with its inducing character at all paired primes, which are units. Thus the sum of $|A_\xi B_\xi|$ over exceptional characters is bounded by the sum fixed in the reserve construction and is $o(1)$.

## Orthogonality and a consequence

Reduction from $G$ to the units modulo $D_0$ is onto by the Chinese remainder theorem. Exactly $[G:K]$ characters are trivial on $K$, and they factor through that reduction. For a compatible $b$, every one satisfies $\overline{\xi(b)}A_\xi B_\xi=1$, since all $r+h$ factors lie in the same class modulo $D_0$. Orthogonality gives the desired probability

$$
\frac{[G:K]+o(1)}{|G|}=\frac{1+o(1)}{|K|}.
$$

Multiplication by $2^h\binom nr$ gives the count. The error bounds are independent of $b$ and uniform over the full interval for $r$.

For example, let $T$ be a positive squarefree integer coprime to $L'$ and to all available primes in the pairs and $\mathcal P'$. Assume $p-1\mid L'$ for every $p\mid T$ and $Ta^{r+h}\equiv1\bmod D_0$. Taking $b=T^{-1}$ modulo $L'$ makes the product, after multiplication by $T$, squarefree, composite and congruent to one modulo $L'$. Every prime divisor minus one divides $L'$, so Korselt's criterion yields a Carmichael number. If disjointness is checked after selection, this conclusion still holds for each disjoint realization.

## Attribution

[Granville with Claude, proof of Proposition 1.4](https://arxiv.org/pdf/2612.25606v1#page=3) bounds a set of exceptional characters by a second moment and introduces auxiliary primes before applying character orthogonality. The argument here uses one choice per pair and a coefficient bound for fixed-size subsets to address exact lengths and arbitrary compatible targets. The uniform prime sum estimate is stated explicitly above so that this use can be checked separately from the counting argument.
