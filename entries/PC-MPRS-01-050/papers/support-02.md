# Two alternate estimates for the weighted prime sum

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-050](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-050) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

Use natural logarithms. Let $L=\log X$, $\ell=\log L$, $a=\log\ell$, $P=L/\ell^2$ and $I(s_0)=\ell$, where $I(v)=\int_0^v(e^t-1)\,dt/t$. Suppose $P\le z\le2L$, $w=\log z$, $s=s_0+O(a/\ell)$ and $\alpha=1-s/w$. Write $r_q=q^{-\alpha}$ for each prime $q$. For an integer $H$ with $\omega(H)\le\pi(z)$ put

$$
 B=\prod_{q\le z}(1-r_q)^{-1},\qquad
 B_H=\prod_{q\mid H}(1-r_q)^{-1},\qquad
 A^\pm=\sum_{p\pm1\mid H}p^{-\alpha}.
$$

Here and below the sum runs over primes. We give two routes to $A^\pm\ll B/\ell^2$. The second uses no distribution theorem for smooth numbers. The finite Euler product refinement and the explicit constant require a separate estimate.

Partial summation of $(q^{s/w}-1)/q$ against the prime number theorem and Mertens' product give $\log B=\log w+\gamma+I(s)+o(1)=\ell+O(a)$. Indeed the contribution of higher powers to the change from $s=0$ is $O(s/w)$, and the error on the first powers is $O(s/w+e^s/w^2+(s/w)\int_{\log2}^w e^{sv/w}v^{-2}\,dv)=o(1)$ by splitting at $w/2$. This also holds for $s$ shifted by a bounded constant, with the final evaluation $\ell+O(a)$ only for the original range. Here $e^{s_0}\sim a\ell$ by integration by parts. Rearrangement gives $B_H\le B$. For the external primes we have

$$
 W=\sum_{q\mid H,\ q>z} r_q\le\pi(z) z^{-\alpha}\le(1+o(1))a,
 \qquad\prod_{q\mid H,\ q>z}(1-r_q)^{-1}=\exp(W+o(1)).
$$

## Block weights

For a set of primes let $U_h$ be the alternating sum of the intersection indicators of at most $h$ hit events, including the empty set, with $h$ even. This nonnegative upper bound for no hits has excess at most $\binom{j}{h+1}$ when $j$ events occur, by the binomial identity. For independent events of total probability at most $C$, its mean excess is at most $C^{h+1}/(h+1)!$.

Group any chosen odd primes up to $Z$ into the intervals $(Z^{2^{-j-1}},Z^{2^{-j}}]$, $j\ge0$, using only nonempty groups. Take the product $U$ of the weights of orders $h_j=2(1+j)$. For divisibility events this is $\sum_{d\mid n}\lambda_d$ with $|\lambda_d|\le1$, supported on squarefree $d\le Z^8$ because $\sum h_j2^{-j}=8$. For independent events of probabilities $g(q)\le2/q$,

$$
 0\le\mathbb E U\ll\prod_q(1-g(q)).
$$

Each block has probability sum bounded by an absolute $C$ by Mertens' theorem. Its no-hit probability is at least $e^{-3C}$ and the relative errors are summable over $j$. For two families, mutually exclusive at each prime and independent across primes, the same estimate holds for the expectation of the product of the two weights with $g$ equal to the sum of their probabilities. Indeed in each block the two single errors are bounded as before. The mixed error is bounded by $(C^{h_j+1}/(h_j+1)!)^2$ by summing over disjoint choices of hit primes.

## First route using Harper

We may assume $H$ even, as otherwise only 2 is possible. Write $p\pm1=dm$, where $d$ uses primes dividing $H$ above $z$ and $m$ is $z$-smooth. There are at least as many missing primes below or equal to $z$ as external primes, and each missing weight dominates each external weight. Choose a set $\mathcal M$ of missing primes with $\sum_{\mathcal M}r_q\in[W,W+1]$ by stopping when the lower endpoint is reached. All are odd. Relax the exponents of $d$ and $m$, retaining the exclusions at $\mathcal M$.

The weighted mass of $m$ outside $\exp(\ell^2/2)<m\le\exp(\ell^3)$ is $O(Be^{-c\ell})$ for an absolute $c>0$. For the lower tail shift $s$ by $-1/2$. The log of the relative bound is $\ell^2/(4w)+I(s-1/2)-I(s)+o(1)=(1/4+e^{-1/2}-1+o(1))\ell$. For the upper tail shift by $1/2$ to obtain $-\ell^3/(2w)+O(\ell)$. The external mass $\exp(W+o(1))$ is harmless, and $p^{-\alpha}\le2(dm)^{-\alpha}$ works for both signs.

Use $Z=\exp(\ell^2/1000)$ and $U$ for odd primes through $Z$, applied to $dm\mp1$. Also use $V=U_h$ on the divisibility events at $\mathcal M$ for $m$, with $h=2\lceil20a\rceil$. In the central interval the prime event with the exclusions is bounded by $VU$. Expand both weights. A term $v\mid m$ from $V$ has $v\le z^h$, and a term $f\mid dm\mp1$ from $U$ has $f\le Z^8$. If $(dv,f)>1$ the term vanishes. Otherwise $m=vn$ with $n$ in the reduced class $\pm(dv)^{-1}\bmod f$. At each endpoint $x$ in the interval put $x'=x/v$ and $u=\log x'/w$. Then $\ell\ll u\ll\ell^2$. For $j=\lfloor u\rfloor$,

$$
 \Psi(x',z)\ge\binom{\pi(z)}{j}\ge(\pi(z)/j)^j=(x')^{1-o(1)}.
$$

Thus $Q=Z^8\le\sqrt{\Psi(x',z)}$, and $(\log x')^C\le z\le x'$ for every fixed $C$. [Harper, Theorem 1](https://arxiv.org/pdf/1208.5992v1#page=3) bounds the sum over $f\le Q$ of the maximum absolute progression error over reduced classes by

$$
 \ll \Psi(x',z)(e^{-c u/\log^2(u+1)}+z^{-c})
  +\sqrt{\Psi(x',z)}Q(\log x')^{7/2}\ll e^{-c'\ell/a^2}\Psi(x',z).
$$

The main term for a reduced class is the count of smooth numbers coprime to $f$ divided by $\varphi(f)$. Use partial summation, with $x^{-\alpha}\Psi(x/v,z)\le v^{-\alpha}B$ and $\alpha\int_0^\infty\Psi(x/v,z)x^{-1-\alpha}\,dx=v^{-\alpha}B$. Summing $v^{-\alpha}$ costs at most $\exp(W+1)$. The error after summing $d$ is $o(B/\ell^2)$.

Recombining the main terms first restores $V(m)$. The remaining factor for each $m$ is $\sum_{(f,dm)=1}\lambda_f/\varphi(f)$, the expectation of $U$ for independent events of probabilities $\mathbf1_{q\nmid dm}/(q-1)$. It lies between zero and $O((dm/\varphi(dm))/\log Z)$ by the block bound and Mertens' theorem. Extend this nonnegative main term to all $m$. Here $d/\varphi(d)=O(1)$ by the bound on the number of external primes. The weights $m^{-\alpha}m/\varphi(m)$ have total $B\prod_{q\le z}(1+r_q/(q-1))\ll B$. After normalization the divisibility events are independent with probabilities $qr_q/(q-1+r_q)\ge r_q$. Their sum on $\mathcal M$ lies between $W$ and $W+O(1)$. Thus $\mathbb E V\le e^{-W}+(W+O(1))^{h+1}/(h+1)!\le e^{-W}+\ell^{-20}$. This absorbs the external mass and proves the first estimate.


## Second route using the multiplicative large sieve

If $B_H\le B/\ell^2$ then $A^\pm\le2B_H$ directly. Otherwise sample $n$ with mass $n^{-\alpha}/B_H$ on integers supported on primes dividing $H$. The exponents are independent with probabilities $(1-r_q)r_q^j$ at $j\ge0$. It suffices to bound the probability of $n\mp1$ being prime by $O(\ell^{-2})$.

Let $\mathcal P=\{q\mid H:\sqrt z<q\le z\}$ with $q$ prime, and $M=\sum_{\mathcal P}r_q$. Then $M=(1+o(1))\ell$. Indeed the full sum is $\log B_H+O(1)=\ell+O(a)$, the external contribution is $O(a)$ and the smaller primes contribute $O(e^{s/2}a)=o(\ell)$. Except for probability $O(e^{-c\ell})$, no prime above $z^2$ occurs, every prime in $\mathcal P$ has exponent at most one, and their number $j$ lies in $[\ell/2,2\ell]$. Use respectively $\pi(z)z^{-2\alpha}$, $\sum_{\mathcal P}r_q^2\le z^{-\alpha/2}M$, and the Chernoff bounds for independent indicators.

Condition on these events and the count $j$. In random order the selected primes have the law of $j$ independent draws $Q_i$ of probabilities $r_q/M$ conditioned on distinctness, because the odds of exponent one against zero are $r_q$. Collision probability in the independent model is at most $\binom j2 z^{-\alpha/2}/M=o(1)$. For a nonnegative test we may drop the conditioning at a relative cost $1+o(1)$. The part $V$ from primes outside $\mathcal P$ up to $z^2$ retains its independent geometric law. Write

$$
 N=V\prod_{i\le j}Q_i,\qquad
 Z_0=e^{\ell/100},\quad Z_1=e^{3\ell},\quad Z_2=e^{\ell^2/1000}.
$$

Use the block weights $U_0,U_2$ on odd primes through $Z_0$ and primes in $(Z_1,Z_2]$, respectively. We have $N\ge z^{j/2}$, so $N\mp1>Z_2$ eventually. Also all factors of $N$ are below $Z_1$.

### The first block

For $m=V\prod_{i=2}^j Q_i$, positivity gives

$$
 M\mathbb E_{Q_1}U_0(mQ_1\mp1)
 \le\sum_{\sqrt z<h\le z}h^{-\alpha}U_0(h)U_0(mh\mp1).
$$

For divisors $d,f$ in this expansion, there is one class modulo $df$ if $(d,f)=(m,f)=1$ and none otherwise. The weight of that class is $(df)^{-1}\int_{\sqrt z}^z t^{-\alpha}\,dt+O(z^{-\alpha/2})$ by partial summation. Total error is $O(Z_0^{16}z^{-\alpha/2})=O(e^{-c\ell})$. The main term is the integral times the expectation for two exclusive events of probabilities $1/q$ and $\mathbf1_{q\nmid m}/q$ at each odd prime. The block estimate bounds this expectation by

$$
 \ll (\log Z_0)^{-2}\prod_{3\le q\le Z_0,\ q\mid m}(1-1/q)^{-1}.
$$

The integral is $O(e^s w/s)=O(\ell^2)$. The product, averaged over $m$, is at most $\prod_{q\mid H}(1+r_q/(q-1))\ll1$ since only $V$ has these small prime factors. Dividing by $M$ gives $\mathbb E U_0(N\mp1)\ll1/\ell$.

### The second block

Expand $U_0U_2$ in squarefree $d\le Z_0^8,f\le Z_2^8$ respectively. Their supports are coprime. Use Dirichlet characters to express the congruence $N\equiv\pm1\bmod df$. Since $(N,f)=1$, the part principal modulo $f$ is

$$
 \mathbb E U_0(N\mp1)\sum_f\lambda_f'/\varphi(f)
 \ll \ell^{-1}\prod_{Z_1<q\le Z_2}(1-1/(q-1))\ll\ell^{-2}.
$$

Here $\lambda'_f$ are the coefficients of $U_2$ and we used the block bound with probabilities $1/(q-1)$. Every remaining character has primitive conductor $g$ divisible by a prime above $Z_1$. Put $df=gh$, $Q=Z_0^8 Z_2^8$. As $df$ determines both $d,f$, and the inducing character has only one lift to that modulus, the total absolute error is bounded by

$$
 \sum_{h\le Q}\frac1{\varphi(h)}
 \sum_{\substack{Z_1<g\le Q/h\\(g,h)=1}}\frac1{\varphi(g)}
 \sum_{\chi\bmod g}^{*}
 \left|\mathbb E\left(\chi(N)\mathbf1_{(N,h)=1}\right)\right|.
$$

The star restricts the sum to primitive characters. For each $h$ split the conductors into dyadic ranges $F<g\le2F$ with $F\ge Z_1/2$, $F\le Q$. Choose $k=\lceil6\log(2F)/w\rceil$ for this range. Since $\log Q\le0.009\ell^2$ and $w\ge0.9\ell$ eventually, $2k\le j$. Split the first $2k$ draws into two independent groups of size $k$. If $D$ is the product in the first group, the displayed absolute expectation is at most $|\mathbb E(\chi(D)\mathbf1_{(D,h)=1})|^2$ by independence and multiplicativity. The mass $b_D$ satisfies

$$
 (2F)^3\le z^{k/2}\le D\le z^k,\qquad
 b_D\le k!M^{-k}D^{-\alpha}\le\exp(O(ka))/D .
$$

The first inequality for the mass counts possible orderings. For $U<D\le2U$ we have $\sum b_D^2\le\exp(O(ka))/U$. The multiplicative large sieve, for instance [Larsen, Lemma 8](https://arxiv.org/pdf/2504.09056v2#page=20), gives

$$
 \sum_{F<g\le2F}\frac1{\varphi(g)}\sum_{\chi\bmod g}^{*}
 \left|\sum_{\substack{U<D\le2U\\(D,h)=1}}b_D\chi(D)\right|^2
 \ll\frac{F^2+U}{F}\frac{\exp(O(ka))}{U}
 \ll\frac{\exp(O(ka))}{F}.
$$

Combining the $O(\ell^2)$ dyadic product intervals by Cauchy–Schwarz costs at most $O(\ell^4)$. As $ka=O(a\log F/\ell)=o(\log F)$, each conductor range contributes $F^{-1+o(1)}$ uniformly. Finally $\sum_{h\le Q}1/\varphi(h)\ll\log(2Q)$ gives total error $O(e^{-c\ell})$. The two blocks therefore give the desired probability $O(\ell^{-2})$ for either sign.

## Consequence for a count over moduli

For $s=s_0-a/\ell$ and $z=\max(P,p_K)$ with $K=\omega(H)$, $p_0=1$, write $A_H^*=\sum_{d\ {\rm squarefree},\ \lambda(d)=H}d^{-\alpha}$. Including the factor 2 in $d$ costs at most a factor two. The following estimate uses $\alpha=\alpha(K)$ chosen before summing the corresponding class.

$$
 \log\sum_{H\le X} X^\alpha H^{-1+3(1-\alpha)} A_H^*
 \le L-Ls_0/\ell-P(2a^2+ab-b^2+2b+O(1)).
$$

For completeness, each full power $q^e\parallel H$, $q>L^4$, must divide $p-1$ for a prime $p\mid d$. Group these powers by the same chosen prime. A block of product $D$ costs at most $D^{-\alpha}B_H$ since $p-1$ divides $H$. The remaining subset costs at most $\exp(A^-)$, where $A^-$ sums the primes with $p-1\mid H$. Relax the distinctness of the chosen primes only after bounding the remaining subset. An inserted power joins one of at most $K$ blocks or starts a new one, giving

$$
 A_H^*\le 2\exp(A^-)\prod_{q^e\parallel H,\ q>L^4}(B_H+K)q^{-e\alpha}.
$$

Here $B_H+K\ll L$ and $A^-\ll P$. Since $K\le L/\log2$, summing each class of $K$ distinct primes costs at most $J^K/K!$ after removing the common factor $2X^\alpha\exp(O(P))$, where $\tau=1-\alpha$ and

$$
 J=\sum_{q\le L^4}(q^{1-3\tau}-1)^{-1}
 +O(L)\sum_{q>L^4}(q^{2-4\tau}-1)^{-1}\le\ell^{O(1)}.
$$

Thus the log cost of the class is at most $(1-\tau)L-K\log K+O(aK+P)$. Put $h=z/P$. Then $\tau L=Ls_0/\ell+P(2as_0-s_0\log h-a+o(1))$ uniformly since $1\le h\le(1+o(1))\ell^2$ by the prime number theorem. When $h>1$ we have $K\log K-O(aK)\ge(1-O(a/\ell))hP$. Minimize $(1-O(a/\ell))h-s_0\log h$ to get $s_0-s_0\log s_0+o(1)$. At $h=1$ the lower bound $-o(P)$ for the cost suffices since this minimum is eventually negative. Now use $s_0=a+\log a+(\log a-1)/a+O((\log a)^2/a^2)$ and sum the $O(L)$ classes. An additional multiplicative cost $\exp(o(P))$ preserves this precision. A cost $\exp(O(\tau L/\ell))$ instead loses $O(aP)$ on the logarithmic scale.
