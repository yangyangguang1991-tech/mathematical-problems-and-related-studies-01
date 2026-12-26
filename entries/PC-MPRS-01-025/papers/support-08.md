# Weighted counts by a maximal divisor

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-025](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-025) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

We stratify the count by the number of prime divisors of the Carmichael function of a selected divisor. The bound permits a separate exponent in each class and exponential weights in the total number of prime factors. The complementary divisor is estimated even when it has only two prime factors, and a single prime may supply several full prime powers.

## Parameters

All logarithms are natural. Let $L=\log X$, $\ell=\log L$, $a=\log\ell$ and $P=L/\ell^2$ as $X$ tends to infinity.

## A stratification by maximal divisors

Let $\lambda$ be the Carmichael function, $\lambda(1)=1$, and let $\omega$ count distinct prime factors. For each Carmichael number $N\le X$, take a divisor $d$ maximal under divisibility subject to $d\lambda(d)\le X$, breaking ties by the smallest numerical value. This is possible since 1 is eligible. Write $H=\lambda(d)$ and $K=\omega(H)$. For $u>0$ let $C_K(X;u)$ be the sum of $u^{\omega(N)}$ over these $N$ with the specified $K$.

**Counting lemma.** In a fixed nonempty class take $0\le\tau=O(a/\ell)$, $\alpha=1-\tau$, $|\log u|=O(\sqrt\ell)$ and define

$$
B_H=\prod_{q\mid H}(1-q^{-\alpha})^{-1},\qquad
 A_H=\sum_{\substack{p>2\\p-1\mid H}}p^{-\alpha}.
$$

Here $p,q$ are prime. Suppose $u B_H\ll L$ uniformly for the moduli in the class. Then

$$
\log C_K(X;u)\le(1-\tau)L-K\log K+
 O((a+|\log u|)K)+\max_H uA_H+o(P).
 \tag{C1}
$$

The maximum may be taken over just the moduli that occur. Use $0\log0=0$. The constants are uniform under fixed constants in the hypotheses. The same proof applies to any subcollection in the class.

### The complementary factor.

Korselt's criterion gives odd squarefree $N$ and $p-1\mid N-1$ for every $p\mid N$. Write $R=X/d$, $m=N/d$. Then $H\le R$ and $dm\equiv1\bmod H$, leaving at most $2R/H$ possibilities. For each $p\mid m$, maximality gives
$R<p\operatorname{lcm}(H,p-1)<Hp^2$.
If $m$ has at least three prime factors, $R\ge m>(R/H)^{3/2}$, so $R<H^3$.

When $R>H^3$ it remains to consider $m=1,p,qp$ with $q<p$. For $1\le v\le X$ and $Z\ge1$,

$$
\#\{j\le Z:j\mid v\}\le Z^{1/3}\prod_{q\mid v}(1-q^{-1/3})^{-1}
 \le Z^{1/3}\exp(O(L^{2/3})).
$$

Indeed $\omega(v)\le L/\log 2$ and bounding the sum of inverse cube roots by that over the first $O(L)$ integers suffices. For $m=p$, $d>1$ by compositeness and $p-1\mid d-1$. For $m=qp$, $q\le\sqrt R$ and $p-1\mid dq-1$ with $1\le dq-1\le X$. Sum the divisor bound using $\sum_{j\le\sqrt R}(R/j)^{1/3}\ll R^{2/3}$. This gives at most $R^{2/3}\exp(O(L^{2/3}))$ complements. Raise this bound to $3\tau$ and the congruence bound to $1-3\tau$, then multiply. For $R\le H^3$ the congruence bound alone suffices. Together,

$$
\#\{m\}\le 2R^{1-\tau}H^{-1+3\tau}\exp(O(\tau L^{2/3})).
$$

For $R>H^3$ the additional weight $u^{\omega(m)}$ is at most $\max(1,u^2)$. For $R\le H^3$ and $\log m\le L^{2/3}$ it is at most $\exp(O(L^{2/3}\sqrt\ell))=\exp(o(P))$. Otherwise the elementary factorial lower bound $m\ge\omega(m)!$ gives $\omega(m)\ll\log m/\ell\le3\log H/\ell$ up to an absolute constant. Thus in all cases we may use

$$
\sum_m u^{\omega(m)}\le R^{1-\tau}H^{-1+3\tau+\nu}\exp(o(P)),
 \qquad \nu=C|\log u|/\ell
 \tag{C2}
$$

for an absolute $C$. Here $\tau L^{2/3}=o(P)$.

### Summing over divisors with a given modulus.

Every full power $q^e\parallel H$ with $q>L^4$ divides $p-1$ for some $p\mid d$, since $d$ is squarefree. Assign each such power to one of its possible primes. Group powers with the same assigned prime into blocks. If $D$ is the product of a block, the weight sum for its assigned prime is at most

$$
\sum_{\substack{D\mid p-1\\p-1\mid H}}u p^{-\alpha}
 \le u D^{-\alpha}\sum_{v\mid H/D}v^{-\alpha}\le u B_H D^{-\alpha}.
$$

For distinct assigned primes the remaining primes have combined subset weight at most $\exp(uA_H)$. After this estimate we can drop distinctness in the upper bound for the assignments. If $j$ powers have been processed, the next power can join at most $j$ blocks or start a new block at cost $u B_H$. Hence, summing over all partitions,

$$
\sum_{\substack{d\ {\rm odd,\ squarefree}\\\lambda(d)=H}}
 u^{\omega(d)}d^{-\alpha}\le e^{uA_H}
 \prod_{\substack{q^e\parallel H\\q>L^4}}(uB_H+K)q^{-e\alpha}.
 \tag{C3}
$$

Each valid $d$ is counted at least once. Requiring one distinct prime per large power at the outset could omit valid divisors.

### Summing the moduli.

Use (C2) and (C3), replace $uB_H+K$ by $C_1 L$ before extending the sum to arbitrary moduli with $K$ distinct prime divisors, and keep $\tau,u$ fixed. Apart from $X^\alpha\exp(\max_H uA_H+o(P))$, the sum is at most $V^K/K!$, where

$$
V=\sum_{q\le L^4}\frac1{q^{1-3\tau-\nu}-1}
 + C_1L\sum_{q>L^4}\frac1{q^{2-4\tau-\nu}-1}.
$$

Indeed ordering the distinct primes introduces $K!$, and unrestricted repetition then gives an upper bound. The first sum is $O(L^{12\tau+4\nu}\sum_{q\le L^4}1/q)$ and the second is $O(L^{-3+16\tau+4\nu})$ by summing over integers. Thus $\log V\le O(a+|\log u|)$. Stirling's inequality gives (C1).

The classical use of divisors and congruences in this problem is visible in [Pomerance, Selfridge and Wagstaff, proof of Theorem 6, p. 1014](https://math.dartmouth.edu/~carlp/PDF/paper25.pdf#page=12). Here the choice of $d$ allows different $\tau$ in different classes, and $K$ concerns $\lambda(d)$, which may have fewer prime factors than $\lambda(N)$.
