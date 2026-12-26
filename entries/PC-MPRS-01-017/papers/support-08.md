# How the saving in the weighted prime sum enters the upper bound

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-017](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-017) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

Let $C(X)$ count Carmichael numbers through $X$. Put $L=\log X$, $\ell=\log L$, $a=\log\ell$, $b=\log a$, $P=L/\ell^2$ and $I(s)=\int_0^s(e^t-1)\,dt/t$. Write $I(s_0)=\ell$, $\mu=I'(s_0)$. The logarithms are natural. For a divisor $d$ maximal under divisibility subject to $d\lambda(d)\le X$, write $H=\lambda(d)$, $K=\omega(H)$, $p_K$ for the $K$th prime with $p_0=1$, $z=\max(P,p_K)=hP$ and $w=\log z$. Here $\lambda$ denotes the Carmichael function. Use the least such maximal divisor if several occur. The prime number theorem gives $\vartheta(p_K)\le\log H\le L$ and $z\le(1+o(1))L$.

## Three estimates

Take $\kappa=0,1,2$ and a fixed $C_\kappa>0$. With $\gamma$ denoting Euler's constant, set

$$
 U_\kappa=(3-\kappa)a+\gamma+\log C_\kappa,\quad
 s=s_0-U_\kappa/\mu,\quad \tau=s/w,\quad\alpha=1-\tau.
$$

The input at this particular value of $s$ is

$$
 A_H=\sum_{\substack{p>2\\p-1\mid H}}p^{-\alpha}
 \le (C_\kappa+o(1))\frac{B_z}{\ell^\kappa},\qquad
 B_z=\prod_{q\le z}(1-q^{-\alpha})^{-1}.
 \tag{A}
$$

Here and below $p,q$ are prime. The required error is uniform in $H$. Write $B_H'=\prod_{q\mid H}(1-q^{-\alpha})^{-1}$. Rearrangement gives $B_H'\le B_z$. By the prime number theorem with its classical error term, as in (S1) of the accompanying proof,

$$
 \log B_z=\log w+\gamma+I(s)+o(1)
 =\ell-(2-\kappa)a-\log C_\kappa+o(1).
$$

Indeed $I''(s_0+O(a/\ell))=O(\ell)$, so the Taylor remainder is $O(a^2/\ell)$. Thus $B_H'\ll L$ and (A) gives $A_H\le(1+o(1))P$. For $\kappa=0$, evenness of $p-1$ gives $A_H\le2^{-\alpha}B_H'$ by summing over integers supported on primes of $H$. This suffices with $C_0=1/2$. For $\kappa=2$ the weighted sieve in the accompanying proof gives $C_2=16/5$ using [Pascadi, Theorem 6.4](https://arxiv.org/pdf/2505.00653v2#page=38), or $C_2=4$ using [Harper, Theorem 1](https://arxiv.org/pdf/1208.5992v1#page=3). The following elementary route to $\kappa=1$ clarifies the effect of one power of $\ell$.

## Marking a prime factor

Assume $s=s_0+O(a/\ell)$, with a fixed implied constant. If $B_H'\le B_z/\ell$ there is nothing to prove. Otherwise $\sum_{q\mid H}q^{-\alpha}=\log B_H'+O(1)\ge\ell-O(a)$. Primes through $\sqrt z$ contribute at most $O(a+I(s/2)+1)=o(\ell)$ by the same prime summation. Those above $z$ contribute at most $\pi(z)z^{-\alpha}=O(a)$. Therefore $\mathcal Q=\{q\mid H\colon\sqrt z<q\le z\}$ has total weight $M\ge(1-o(1))\ell$.

Assign mass $n^{-\alpha}/B_H'$ to integers supported on primes of $H$. The indicators of divisibility by the primes of $\mathcal Q$ are independent with means $q^{-\alpha}$. The probability that their sum is below $\ell/2$ is at most $2^{\ell/2}e^{-M/2}\le e^{-c\ell}$ by Markov's inequality applied to two raised to the negative of that sum. In all other cases mark each of these prime factors of $p-1=rq$ in turn. Dropping $q\mid H$ in the resulting upper bound gives

$$
 A_H\le e^{-c\ell}B_H'+\frac2\ell
 \sum_{\operatorname{rad}(r)\mid H}r^{-\alpha}
 \sum_{\substack{\sqrt z<q\le z\\rq+1\ {\rm prime}}}q^{-\alpha}.
$$

Uniformly for every positive integer $r$, the number of primes $T/2<q\le T$ with $rq+1$ prime is

$$
 \ll (2r/\varphi(2r))^2 T/(\log T)^2+T^{1/2}.
$$

To see this, take $Z=T^{1/12}$ and squarefree $v\le Z$ coprime to $2r$. The polynomial $n(rn+1)$ excludes two classes at each prime dividing $v$. Put $f(v)=2^{\omega(v)}/v$, $g(v)=\prod_{q\mid v}2/(q-2)$ and $G=\sum_v g(v)$. Solve $\sum_{v:\,d\mid v}\lambda_v f(v)=\mu_{\rm M}(d)g(d)/G$ on this set by Möbius inversion, with $\mu_{\rm M}$ the Möbius function. Then $\lambda_1=1$ and $|\lambda_v|\le g(v)/f(v)\le v$, since $\sum_{j:\,v\mid j}g(j)\le g(v)G$ where the sum runs over eligible multiples $j$ of $v$.

For a prime pair both primes exceed $Z$ for large $T$, so the square of $\sum_{v\mid n(rn+1)}\lambda_v$ equals one. On summing the square over the interval the main term is at most $T/G$ by $1/f((v,j))=\sum_{d\mid(v,j)}1/g(d)$. The rounding error is $O(\sum_{v,j\le Z}vj\,2^{\omega([v,j])})=O(Z^6)$. In the expansion of $\prod_{q\le Z^{1/8},\,q\nmid 2r}(1+g(q))$, normalize by the product. Each prime is selected with probability $2/q$, so the expected logarithm of the selected product is at most $(1/4+o(1))\log Z$. At least half the mass contributes to $G$. Since $1-2/q\le(1-1/q)^2$, Mertens' theorem gives $G\gg(\varphi(2r)\log Z/(2r))^2$. This proves the prime-pair estimate.

Sum dyadically for $\sqrt z<q\le z$. The factor $z^\tau/(\tau w^2)=e^s/(sw)$ is bounded. The inner weighted sum is thus $O((r/\varphi(r))^2)$. Its extra factor has bounded mean because

$$
 \sum_{\operatorname{rad}(r)\mid H}r^{-\alpha}(r/\varphi(r))^2
 =B_H'\prod_{q\mid H}\left(1+q^{-\alpha}((1-1/q)^{-2}-1)\right)\ll B_H'
$$

for $\alpha\ge3/4$. This proves (A) with some absolute $C_1$. One may first work with $|s-s_0|\le 5a/\ell$ and then choose $C_1$, since the prescribed shift eventually lies in this interval for every fixed choice.

## Minimization

By the counting lemma (C1) in the accompanying proof with weight one, a nonempty class contributes at most

$$
 \exp\{L-\tau L-K\log K+O(aK)+(1+o(1))P\}.
$$

Use $0\log0=0$. From $I(s_0)=\ell$ one obtains $\ell/\mu=1+1/s_0+O(s_0^{-2})$ and $s_0=a+b+(b-1)/a+O(b^2/a^2)$ by two integrations by parts. Uniformly for $0\le\log h\le2a+o(1)$,

$$
 \tau L=Ls_0/\ell+
 P(2as_0-s_0\log h-U_\kappa-(3-\kappa)+o(1)).
$$

For $p_K>P$ the cost $K\log K-O(aK)$ is at least $\eta hP$ with $\eta=1-O(a/\ell)>0$ by the prime number theorem. The minimum of $\eta h-s_0\log h$ is $s_0-s_0\log s_0+s_0\log\eta$, whose last term is $o(1)$. If $p_K\le P$, the cost is at least $-o(P)$ and $h=1$, which suffices as the minimum tends to minus infinity. There are $O(1+L)$ classes. Substituting the expansion of $s_0$ only in the correction yields

$$
 \log C(X)\le L-Ls_0/\ell
 -P\left(2a^2+ab+(\kappa-2)a-b^2+2b+
 \kappa-6-\gamma-\log C_\kappa+o(1)\right).
$$

In particular the one-power argument loses a term of order $aP$ against the two-power estimate. Keeping $s_0$ implicit in the leading term is essential at this precision.
