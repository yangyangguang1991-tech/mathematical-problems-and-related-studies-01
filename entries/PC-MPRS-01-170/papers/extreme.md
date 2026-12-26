# Height concentration in residue classes and many large values

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-170](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-170) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

Use the [main paper](manuscript.pdf), in particular Sections 2, 6 and 15. Section 2C of that paper gives a larger limiting lower bound for the maximum using the Subspace Theorem. The result below estimates how many high points occur and gives a concentration estimate for arbitrary moduli. It does not require a normal limit in an individual residue class.

Put

$$
 \lambda=\log3,\quad a=\log(3/2),\quad p=2/9,\quad
 \mu=a-p\log2,\quad g=(1+p)/\mu,\quad w=\lambda/\mu,\quad
 \kappa_*=\mu/(\lambda+\mu).
$$

## A bound for every residue class

Let $M\ge e$, $t=\log M$ and $1\le q\le M$. Choose $n$ uniformly from the integers in $[1,M]$ in a fixed class $r\bmod q$. Write $v=\nu_3(q)$, $d=D_v(r)$ for the extra count after the $v$ formal rounds determined by the class, and $c=(2/3)^v2^d$. Put

$$
 E=\max\{0,\log(qc)-\kappa_*\log(Mc)\}.
$$

For absolute positive constants $C,c_0$ and all $u\ge0$,

$$
 \Pr\{|h(n)-gt-w(d-pv)|> C(E+u\sqrt t)\}
 \le C\exp(-c_0 u^2). \tag{A}
$$

In particular for $3\nmid q$ and $q\le M^{\kappa_*}$ the shift and the term $E$ vanish. The estimate gives a uniform $O_s(t^{s/2})$ bound on every fixed absolute centered moment of order $s>0$ in that range.

### The case of a modulus coprime to three

Here $c=1,v=d=0$. By the deterministic height bound $O(1+\log n)$, after increasing $C$ it suffices to take large $t$, $1\le u\le\sqrt t$ and $E\le10^{-3}t$. Set $S=u\sqrt t$, $\eta=10^{-3}$ and

$$
 b=\left\lfloor\min\left(\frac{t}{\lambda+\mu},\frac{\log(M/q)}{\lambda}\right)\right\rfloor .
$$

There are at least $3^b$ sample points. The probability of each residue modulo $3^b$ is at most twice its uniform probability because $q$ is coprime to three. Section 6 gives $|D_b-pb|\le\eta S$ except with probability $O(\exp(-c_1 u^2))$. Discard also $n<\sqrt M$, at cost $O(M^{-1/2}+q/M)$.

Append an even number of rounds by putting

$$
 \beta=\tfrac12\log(9/8),\qquad
 R=2\left\lceil\frac{\mu+(1+\mu/\lambda)E+(\eta S+1)\log2}{2\beta}\right\rceil,\qquad j=b+R.
$$

Set $d_-=\lfloor pb-\eta S\rfloor$, $d_+=\lceil pb+\eta S\rceil+R/2$ and $c_\pm=(2/3)^j2^{d_\pm}$. Extra steps cannot be consecutive, so $d_-\le D_j\le d_+$ on the retained sample. By the choice of $b$,

$$
 \log(c_+q)\le\log q-\mu b+(\eta S+1)\log2-\beta R\le0 .
$$

For sufficiently large $t$ we have $R\le0.04t$, $j\le0.8t$, $d_-\ge0$ and $|d_\pm-pj|=O(E+S)$. In particular $(2/3)^j\sqrt M$ grows exponentially in $t$, ensuring that the height identities apply. Write $Y_\pm=\lceil c_\pm M\rceil$, $y_\pm=\lceil c_\pm n\rceil$. Then $e^{0.67t}\le Y_-\le Y_+\le M+1$ and $2^{d_+-d_-}\le e^{0.03t}$. Each value of $y_\pm$ has unconditional mass $O(1/Y_\pm)$, since its preimage contains at most $1+1/(c_\pm q)$ points. We have

$$
 j+d_\pm+g\log(2Y_\pm)=gt+w(d_\pm-pj)+O(1)=gt+O(E+S).
$$

### The two tails

Write $h_0=D_j$ and choose the endpoint $z$ giving the remaining minimum. Then

$$
 h(n)=j+h_0+h(z),\qquad |z-(2/3)^j2^{h_0}n|\le15 .
$$

In $[1,2Y_\pm]$ let $F_\pm$ be the sets of positive integers $x$ with $|h(x)-g\log(2Y_\pm)|>S$. The uniform tail bound of Section 15 gives $|F_\pm|\ll Y_\pm\exp(-c_2u^2)$, allowing a larger constant for bounded $u$.

For the lower tail, descend $h_0-d_-$ times from $z$ to $z_0$. Then $|z_0-y_-|\le17$ and $z_0$ is positive. Thus $h(n)\ge j+d_-+h(z_0)$. A sufficiently large lower deviation forces $z_0\in F_-$. This puts $y_-$ in a set of at most $35|F_-|$ values.

For the upper tail put $L=2^{d_+-h_0}$. Each integer $x$ in $[Lz,L(z+1))$ descends to $z$ in $d_+-h_0$ steps. Hence $h(n)\le j+d_++h(x)$. The entire interval is within $17L$ of $y_+$, with $17L<Y_+$. A sufficiently large upper deviation puts all $L$ integers in $F_+$. Thus the integer interval of radius $17L$ centered at $y_+$ has at least a $1/35$ proportion of its points in $F_+$.

Choose one such interval for each possible bad center. Greedily keep disjoint intervals in order of decreasing length and discard all intervals meeting a chosen one. Each discarded interval lies in the triple-radius enlargement of its chosen neighbor. The number of centers is consequently at most $105|F_+|$. Apply the unconditional point-mass bounds to both sets of centers and include the initial discarded samples. This proves (A) when $3\nmid q$.

### Removing powers of three

Use the same restrictions on $t,u,E$, since $v=O(t)$. Because $qc\ge2^v$ and $c\le4/3$,

$$
 v\log2\le10^{-3}t+\kappa_*(t+\log(4/3)).
$$

Hence $v<0.3t$ and $\log q\le\log(qc)+av<0.32t$ for large $t$. Again discard $n<\sqrt M$ at exponentially small cost. All $v$ rounds are then legal. Their state, count and affine constant are fixed by the class. For an increase of $q$ in the input, the upper endpoint increases by the positive integer $q'=qc=(q/3^v)2^{v+d}$, coprime to three. Both possible endpoints run injectively along progressions in $[1,M']$ with $M'=\lceil cM+15\rceil$. Each full class up to $M'$ has size $O(M/q)$ while the original sample has size comparable to $M/q$. Apply the coprime bound to each full class. Here $\log M'\asymp t$, the new excess is at most $E$ and

$$
 v+d+g\log M'=gt+w(d-pv)+O(1).
$$

Taking the union of at most two exceptional sets proves (A).

## A quantitative family of high vertices

Let $\tau=\log8/\mu$ and

$$
 C_*=\log2\,\frac{3+g(\log8+\tau\log3)}{\log9+\tau\log3}=3.5185373292\ldots,\qquad
 \theta=\frac{\log2+\tau\log3}{\log9+\tau\log3}=0.8666972180\ldots .
$$

For some absolute $C_1,c_3>0$ and every sufficiently large $N$,

$$
 \#\{n\le N:h(n)\ge C_*\log_2N-C_1\sqrt{\log N}\}\ge c_3 N^\theta. \tag{B}
$$

Take $k$ large, $b=\lceil k\tau\rceil$, $q=8^k$, $B=3^b$, $M=qB$, $N_k=9^kB$. Here $\log q\le\mu b$ implies $q\le M^{\kappa_*}$. The two-round maps $T(9s+1)=8s+1$ and $T(9s+7)=8s+6$ satisfy $h(x)=3+h(T(x))$ for the indicated inputs $x>1$. Use $T(1)=1$ formally just to track residues. Each word of $k$ branches selects a unique residue $1\le r\le9^k$. Indeed a change by $9^j$ in the input changes the value after $j$ specified branches by $8^j$, invertible modulo nine. Thus the words give $2^k$ distinct classes. Each $a_r=T^k(r)$ belongs to $[1,q]$ since either map takes its inputs in $[1,9m]$ into $[1,8m]$.

For $1\le j<B$ the number $n=r+9^kj$ is at most $N_k$ and its successive values stay above one, giving

$$
 X=T^k(n)=a_r+qj,\qquad h(n)=3k+h(X).
$$

Including $j=0$ for sampling gives a full class in $[1,M]$. By (A) with a large fixed $u$, after discarding $j=0$ at least half the class has $h(X)\ge g\log M-O(\sqrt{\log M})$. This gives at least $2^k B/2$ values with $h(n)\ge C_*\log_2 N_k-O(\sqrt{\log N_k})$. Since $2^kB\asymp N_k^\theta$ and $N_{k+1}/N_k$ is bounded, taking the largest $N_k\le N$ proves (B).

The lower bound in Section 2C uses a smaller remaining sample and the Subspace Theorem to improve the coefficient for the maximum. Formula (B) retains the explicit exponent for the number of large values.
