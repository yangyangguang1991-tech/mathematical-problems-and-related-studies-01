# Even lengths with prime factors in a prescribed reduced residue class

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-040](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-040) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

An elementary group lemma counts subsets of a specified size with prescribed product after removing a minority of the terms. Combined with a construction of shifted primes, it gives a lower bound at each sufficiently large even length. We optimize the exponent as a function of the size cutoff.

## The count

Fix $m\ge1$ and $(a,m)=1$. For even $R$ and fixed $0<\delta<1/2$ let

$$
X=\exp(R(\log R)^{1+\delta}).
$$

Let $C$ count Carmichael numbers at most $X$ having $R$ prime factors, all at most $X^{1/R}$ and congruent to $a\bmod m$. Then

$$
\liminf_{\substack{R\to\infty\\ 2\mid R}}\frac{\log C}{\log X}
 \ge \frac5{192}\frac{1-2\delta}{1+\delta}. \tag{1}
$$

In particular $C\ge X^{5/192-\delta}$ eventually for $0<\delta<5/192$. The use of even length is confined to an order-two obstruction. For a different estimate valid at both parities see [PC-MPRS-01-027](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-027). For unrestricted existence at all sufficiently large lengths see [Larsen and Wright, Theorem 1](https://math.colgate.edu/~integers/aap15/aap15.pdf#page=1).

## An exact-length lemma

Let $G$ be a finite abelian group of squarefree exponent $\lambda$. Put $J=\log(2|G|)/\log 2$. Given $r$ indexed elements of $G$, suppose that for every character of odd prime order, each value other than one occurs fewer than $r/2$ times. There is a subsequence of $r'\ge r/2$ terms contained in a coset $gH$, where $g^2\in H$. For odd $|G|$ we may take $g=1$. For any $1\le R<r'$ and target $b\in g^RH$, put $k=\min(R,r'-R)$. The number of $R$-subsets of retained indices with product $b$ is

$$
\frac{\binom{r'}R}{|H|}
 \left(1+O\left((r'+1)|H|e^{-k/(2J\lambda^2)}\right)\right).
$$

Other targets are impossible. The same subsequence works for all $R,b$.

Start with all terms in $G$. If a coset of a proper subgroup of the current subgroup, inside the current coset, omits fewer than $T=r/(2J)$ retained terms, keep just the terms in it and repeat there. Each step halves the subgroup size at least, so fewer than $r/2$ terms are lost. If the resulting coset $gH$ has order divisible by an odd prime $\ell$ in $G/H$, its projection to the $\ell$-primary component is nonzero. This component is a vector space over $\mathbb F_\ell$ by squarefreeness. A linear functional nonzero on the projection gives an order-$\ell$ character on $G$ constant and nonidentity on the coset, contrary to the hypothesis. Thus the coset order divides two.

Write the retained terms as $gh_i$. For every nonprincipal character $\psi$ of $H$, every one of its values misses at least $T$ terms. Fix $|v|=1$. Among roots of unity of order dividing $\operatorname{ord}(\psi)$, discard one closest to $\bar v$. All others have distance at least $2/\lambda$ from $\bar v$, by the half-spacing bound. For $u=R/r'$ the identity

$$
|1-u+uz|^2=1-u(1-u)|1-z|^2\qquad (|z|=1)
$$

bounds the product of $1-u+uv\psi(h_i)$ in modulus by $\exp(-2u(1-u)T/\lambda^2)$. The coefficient of $v^R$ obeys the same estimate. For the principal character this coefficient is the binomial probability of $R$ successes, at least $1/(r'+1)$ since $R$ is a mode. Now $2u(1-u)T\ge k/(2J)$. Condition on exactly $R$ indices, which gives a uniform subset. Character inversion at $bg^{-R}$ proves the lemma, including the trivial-subgroup case.

## Choosing a common multiplier

Use fixed exponents with

$$
0<2\sigma<\theta,\quad \rho=\sigma,\quad
 (1+\delta)\theta<\beta<\alpha<1/8,\quad
 \beta<\tau<\theta+\rho,\quad 2\sigma+\tau<3\theta.
$$

Set $\gamma=\tau-\beta>0$, $0<B<5/12$. Choose $y>1$ by

$$
y^\beta\log y=B(\log R)^{1+\delta}-\log m.
$$

For large $R$ the right side is positive. Apply [PC-MPRS-01-042](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-042) with $j=2$, obtaining $Q$ of size $s=\lfloor y^\tau\rfloor$. Put

$$
w=\lfloor y^\beta\rfloor,\quad L=\prod Q,\quad D=\{d\mid L:\omega(d)=w\},
 \qquad U=(m y^w)^{1/B},\qquad K=U/y^w .
$$

Then $\log U\sim(\log R)^{1+\delta}$ and $U^R\le X$.

We use [Alford, Granville and Pomerance, (0.3) and Section 2](https://math.dartmouth.edu/~carlp/PDF/paper95.pdf#page=3). For large $U$ a list of $O_B(1)$ integers larger than $\log U$ suffices. If no member divides $t$ and $t\le\min(U^B,Z/U^{1-B})$, each reduced progression modulo $t$ contains at least $\pi(Z)/(2\varphi(t))$ primes through $Z$. For $t=md$, $Z=dK$ the second constraint holds with equality. For each listed integer dividing $mL$, mark a prime of $Q$ dividing it, possible since $m<\log U$ and $(m,L)=1$. Discard divisors $d$ containing any marked prime. This loses a fraction $O_B(w/s)=o(1)$. Keep the original $D$ for subsequent upper bounds.

For each surviving $d$, the conditions $p\equiv a\bmod m$ and $p\equiv1\bmod d$ define one reduced class. There are $\gg_m K/\log U$ such primes through $dK$. Write $p=1+dk$. For $q\in Q$, imposing $q\mid k$ corresponds to one reduced progression modulo $mdq$. Brun–Titchmarsh gives a total loss at most

$$
\sum_{q\in Q}\frac{2dK}{\varphi(mdq)\log(K/(mq))}
 \ll_{m,B}\frac K{\log U}\sum_{q\in Q}\frac1{q-1}=o(K/\log U).
$$

Here $\varphi(mdq)\ge(q-1)\varphi(md)$ even when $q\mid d$, and $\varphi(d)/d=1-o(1)$ uniformly. Averaging yields one $1\le k<K$, $(k,L)=1$, with $r\gg_{m,B}|D|/\log U$ different primes. They exceed $y$ since $d\ge(y/2)^w$.

## Applying the lemma and optimizing

The group $G=(\mathbb Z/L\mathbb Z)^\times$ has squarefree exponent with $\log\lambda=O(y^\theta\log y)$, and $\log |G|\le s\log y$. By the character bound in [PC-MPRS-01-029](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-029), each nonidentity value of any character of odd prime order $\ell$ occurs at most $O(|D|/\ell)=o(r)$ times among the primes. Indeed $\beta>2\sigma$ and $\ell>y^\alpha\gg\log U$ with ratio tending to infinity.

As $(1+\delta)\theta<\beta$, we have $\lambda=R^{o(1)}$ and $s\log y=R^{o(1)}$. Also

$$
\log r\ge \log\binom sw-O(\log\log U)
 \ge(\gamma-o(1))w\log y,\qquad \log r\le s\log2.
$$

Thus $R=o(r)$ and the lemma has relative error tending to zero. Since $R$ is even, one is an admissible target. Every selected product $N$ is one modulo $L$ and also one modulo $k$. As $(k,L)=1$, each predecessor $dk$ divides $N-1$. Distinct subsets give distinct squarefree composite products, Carmichael by Korselt's criterion. Therefore

$$
\log C\ge R\log(r'/R)-\log|G|+o(1)\ge (B\gamma-o(1))\log X.
$$

Finally take $B$ up to $5/12$, $\beta$ up to $1/8$ from below with $\beta<\alpha<1/8$, and $\theta$ up to $\beta/(1+\delta)$ from below. Take $\sigma=\rho$ just below $\theta/2$ and $\tau$ just below $\theta+\rho$. The last strict inequality $2\sigma+\tau<3\theta$ holds with room to spare, and $\tau>\beta$ is possible precisely in this limit for $\delta<1/2$. Thus $\gamma$ approaches $(1-2\delta)/(16(1+\delta))$. Taking the supremum of the resulting lower bounds proves (1).
