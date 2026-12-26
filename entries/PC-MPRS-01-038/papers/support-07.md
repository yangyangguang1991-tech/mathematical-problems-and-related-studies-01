# Shifted primes with controlled multiplicities and character sums

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-038](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-038) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

We select primes with few distinct prime factors across all their predecessors, a bound on each factor's multiplicity, and simultaneous character cancellation. The number of large prime factors required in each half-predecessor may be any fixed integer at least two.

## Selection theorem

Let $j\ge1$ be a fixed integer. Choose fixed positive numbers with

$$
\theta<\alpha,\qquad (j+2)\alpha<1/2,\qquad
 \rho\le\sigma,\qquad 2\sigma<\theta<\tau<\theta+\rho,\qquad
 2\sigma+\tau<(j+1)\theta .
$$

For every sufficiently large real $y$ set $s=\lfloor y^\tau\rfloor$, $Z=y^\alpha$, $H=\lfloor y^\sigma\rfloor$. There is a set $Q$ of $s$ primes in $(y/2,y]$ such that the following statements hold.

Each $q\in Q$ has $q-1=2p_1\cdots p_l$ with distinct odd primes $p_i>Z$ and the same $l\ge j+1$ for all $q$. The union of the sets of $p_i$ has size $O(y^\theta)$, and no $p_i$ occurs in more than $y^\rho$ predecessors. For every $n\mid\prod_{q\in Q}q$ with $\omega(n)\le H$, every nonprincipal character $\chi\bmod n$ and every complex $v$ of modulus one,

$$
\sum_{\substack{q\in Q\\q\nmid n}}(1-\Re(v\chi(q)))\gg s/H . \tag{1}
$$

Constants can depend on the fixed parameters. Deleting a bounded number of primes preserves these estimates, with the new size in place of $s$.

The starting point is [D. Larsen, Proposition 3 and its proof](https://arxiv.org/pdf/2504.09056v2#page=17). We retain the selection in stages and a large sieve estimate for exceptional characters. Here the number of marked divisors, the thresholds for character tests and the final set size are specified separately. No auxiliary quadratic residue is imposed.

## The initial supply

Mark $j$ different primes in $(Z,2Z]$, with product $a$. For primes $q\in(y/2,y]$ with $q\equiv3\bmod4$, $q\equiv1\bmod a$, sift $(q-1)/(2a)$ by the odd primes at most $Z$. For squarefree $d\le Z^{2+\eta}$ supported on these small primes, $d\mid(q-1)/(2a)$ selects one reduced class modulo $4ad$. Choose $\eta>0$ with $(j+2+\eta)\alpha<1/2$. The moduli for the pairs $(a,d)$ are distinct since the prime factors on the two sides of $Z$ are distinguished. Thus [Bombieri–Vinogradov](https://ford126.web.illinois.edu/sieve2023.pdf#page=35) at both endpoints gives counts

$$
\frac{\operatorname{Li}(y)-\operatorname{Li}(y/2)}{2\varphi(a)\varphi(d)}
 +E(a,d),\qquad
 \sum_{a,d}|E(a,d)|\ll_j y/(\log y)^{j+10}.
$$

Put $X=y^{1-j\alpha}$. All but $O(Z^j/(\log y)^{j+4})$ choices of $a$ satisfy $\sum_d|E(a,d)|\le X/(\log y)^6$. There are $\asymp Z^j/(\log y)^j$ choices by the prime number theorem.

For each good $a$, the unsifted count is $\asymp X/\log y$. Replacing its expected value by that actual count in the main term costs at most $O(X/(\log y)^5)$ in the sum of the errors, since $\prod_{2<p\le Z}(1+1/(p-1))\ll\log Z$. The sieve has local densities $1/(p-1)$ for odd primes, with product comparable to $1/\log Z$ and level $Z^{2+\eta}$. The one-dimensional lower linear sieve gives $\gg X/(\log y)^2$ survivors. See [Larsen, Lemma 1](https://arxiv.org/pdf/2504.09056v2#page=9), taking the sieving exponent relative to $X$ to be $\alpha/(1-j\alpha)$. The Euler product condition on subintervals follows by Mertens' theorem since the local densities differ from $1/p$ by $O(1/p^2)$.

Each $q$ has only $O_{\alpha,j}(1)$ markings because it has at most $1/\alpha$ factors above $Z$. The number of $q$ for which some $p>Z$ has $p^2\mid q-1$ is $O(y/Z)$ by summing over multiples. The cofactor after marking is greater than one. Thus $\gg y/(\log y)^{j+2}$ primes remain with at least $j+1$ odd factors, all distinct.

## Grouping and the exceptional set

Sort the odd factors increasingly and group the primes by $l$ and the dyadic intervals $[U_i,2U_i)$ of the factors, with $U_i$ a power of two times $Z$. There are at most a fixed power of $\log y$ groups. Keep a largest group, so $\prod_i U_i\asymp y$. Independently give each possible odd factor a uniform color from $1$ to $l$. Keep a prime only if factor $i$ has color $i$. The expected proportion retained is $l^{-l}$, so some coloring achieves at least that much. We now have $D\gg y/(\log y)^C$ distinct tuples, called edges, with disjoint sets of possible vertices in the different positions. Each edge identifies exactly one prime $q$.

For $1\le k\le H$ call a primitive character $\psi$ of conductor $f\le y^k$ exceptional at level $k$ if $|D^{-1}\sum_q\psi(q)|>1-1/(8k)$ over these edges. Form the set of products of $2k$ distinct edge primes. It has size $M=\binom D{2k}$ by unique factorization. With replacement the absolute mean of the product character is at least $(1-1/(8k))^{2k}\ge3/4$. Conditioning on distinctness changes the mean by $O(k^2/D)=o(1)$ uniformly. The absolute sum on the product set is therefore at least $M/2$. The multiplicative large sieve, with length $y^{2k}$ and conductor bound $y^k$, bounds the sum of squared character sums over these primitive characters by $O(y^{2k}M)$. Hence there are at most

$$
O(y^{2k}/M)\le y^{(2\sigma+o(1))k} \tag{2}
$$

exceptions at level $k$, using $M\ge(D/(2k))^{2k}$.

## Two sampling steps

For each nonexceptional pair $(k,\psi)$ use weights $1-\Re(v\psi(q))$ for a grid of unit phases with mesh $c/H$ in angle, with $c>0$ small and fixed. Include the constant weight one. The weights lie in $[0,2]$ and each test has total at least $D/(8H)$. Their number is $\exp(O(H\log y))$ by counting all characters up to conductor $y^H$.

In position $i$ select the possible vertices independently with probability $y^\theta/U_i<1$. Keep edges with all vertices selected as they are exposed, one position at a time. Require at most $4y^\theta$ selected vertices in each position and a surviving total for each test between half and twice its conditional expectation. Suppose the preceding positions succeeded. For any test the new total is a weighted sum of independent indicators with each coefficient at most

$$
2(4y^\theta)^{i-1}\prod_{r>i}2U_r .
$$

Its conditional mean is at least $2^{-i}D\prod_{r\le i}(y^\theta/U_r)/(8H)$. The ratio of the mean to the coefficient bound is $\gg y^{\theta-\sigma}/(\log y)^C$. After rescaling the coefficients into $[0,1]$, the multiplicative Chernoff inequalities apply. The vertex count itself has mean at most $2y^\theta$. Since $\theta>2\sigma$, a union bound over all tests and positions gives success with probability tending to one.

Fix a successful choice. The number $D'$ of surviving edges is between a constant times $y^{l\theta}/(\log y)^C$ and a constant times $y^{l\theta}$. The maximum vertex degree is $O(y^{(l-1)\theta})$ and every test has average $\gg1/H$. Draw exactly $s$ of these edges uniformly. For the weight and degree estimates first select independently with probability $s/D'$ and condition on size $s$, a mode of the binomial distribution. The cost in probability bounds is at most $D'+1$. The probability of a given test falling below half its mean is then at most $(D'+1)e^{-c_1 s/H}$ for a constant $c_1>0$. Each vertex count has unconditioned mean $O(y^{\tau-\theta}(\log y)^C)$, below $y^\rho$ by a fixed power. The binomial upper tail therefore costs at most $(D'+1)e^{-c_2 y^\rho}$ for large $y$. Both union bounds tend to zero, since $\tau>2\sigma$ and the number of vertices is polynomial.

An exceptional character with conductor a product of $k$ distinct surviving edge primes has probability at most $(s/D')^k$ of having them all selected, by the exact sampling ratio. Summing (2) gives total failure probability at most

$$
\sum_{k=1}^H y^{(2\sigma+\tau-l\theta+o(1))k}=o(1).
$$

Fix an outcome avoiding all failures. A nonprincipal $\chi$ in (1) is induced by a primitive character of conductor dividing $n$ with some $1\le k\le H$ prime factors. It passed the nonexceptional tests at level $k$. Replacing $v$ by a grid phase changes the sum by at most $cs/H$. The constants in the lower bounds for the test weights are independent of $c$. Choose $c$ sufficiently small. Removing the at most $H$ primes dividing $n$ costs at most $2H=o(s/H)$, and at the remaining primes the two characters agree. This proves (1).
