# Simultaneous quadratic congruences on Carmichael numbers

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-044](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-044) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

This note concerns the displayed conditions in three sections of [Paul Underwood's PrimePages profile](https://t5k.org/bios/page.php?id=181). The three existence questions are posed here. The profile gives finite computational ranges. It does not prescribe these three existence conjectures. Each parameter uses its own quadratic quotient ring.

## The simultaneous assertion

Fix a positive multiple $m$ of twelve and a finite list of positive integer pairs $(c,t)$. For every fixed $\varepsilon>0$ and all sufficiently large $X$ there are at least $X^{1/168-\varepsilon}$ Carmichael numbers $N\le X$ coprime to thirty satisfying all of the following statements. Put $k=\omega(N)$.

* For the two Euler conditions, Fermat congruence and Lucas identity in [PC-MPRS-01-024](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-024), there are at least $((m-8)/2)^k$ choices of $x\bmod N$.
* For the Two Parameter equations in [PC-MPRS-01-033](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-033), every fixed unit $a\bmod N$ admits at least $((m-6)/2)^k$ choices of $b\bmod N$. In particular the same integers work for all nonnegative powers of two as first parameter.
* For every listed pair there are $t$ parameters $x\bmod N$ for the shifted equations of [PC-MPRS-01-043](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-043). Differences of squares within each list are units. The choice $(1,2)$ corresponds to the displayed Double Fermat+Frobenius equations.

The three choices are independent. The threshold depends on all the fixed data. No least-parameter convention is imposed.

## Common modulus

For each fixed $M$ divisible by 120 the required number of Carmichael integers can be obtained with $N$ and all primes $p\mid N$ congruent to $-1\bmod M$. Here is a proof from [D. Larsen, Proposition 1](https://arxiv.org/pdf/2504.09056v2#page=6). Fix a prime $P\equiv-1\bmod M$ by Dirichlet's theorem. Use

$$
 m_0=P,\qquad \ell_0=2,\qquad q_0=\operatorname{lcm}(M,P-1),\qquad a_0=q_0-1 .
$$

Then $(a_0,q_0)=1$, $(a_0-1,q_0)=2$ and $4\nmid\ell_0$. For $0<\delta<\min(1/168,\varepsilon)$ the proposition gives more than $(X/P)^{1/168-\delta}$ squarefree $\Pi\le X/P$ coprime to $2P$ with an even number of prime factors, all satisfying $p\equiv-1\bmod q_0$ and $(p-1)/2\mid P\Pi-1$. Drop $\Pi=1$ if present. Then $N=P\Pi$ is $P\bmod q_0$, hence $P-1\mid N-1$. Every variable prime has odd half-predecessor, so $p-1\mid N-1$ as well. Korselt's criterion applies. The fixed factor and the possible omission of one product are absorbed by the difference of exponents. For another proof of infinitude with a smaller count see [PC-MPRS-01-016](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-016).

Take $M$ divisible also by $2m$. For each $(c,t)$ choose $t+1$ different primes $\ell>5$ congruent to three modulo four. Include in $M$ the factors $2c+1$, $2\ell$ and $4D_\ell$ for $D_\ell=(c+1)^\ell-c^\ell$. A common multiple suffices.

## Local identities and the three constructions

Since $p,N$ are three modulo four, $k$ is odd. For $p\mid N$ write

$$
 e_p=(N-p)/(p-1),\qquad u_p=(e_p,p+1),\qquad v_p=(N+1,p+1).
$$

The integer $e_p$ is divisible by $M/2$ since $M\mid N-p$ and $(p-1,M)=2$. Thus $m$ divides both $u_p$ and $v_p$. At $p$, a unit raised to $(N-1)/2$ gives its Legendre symbol since $(N-1)/(p-1)$ is odd. If that sign is constant over the primes it equals the Jacobi symbol because $k$ is odd.

The norm-one group $U_p$ of the quadratic extension is cyclic of order $p+1$. Its elements $w\ne\pm1$ give traces $T=w+w^{-1}$ with nonsquare $T^2-4$. The trace determines an inverse pair. Moreover

$$
 (T+2)^{(p-1)/2}=w^{-(p+1)/2},\qquad
 z^{N+1}=z^{p+1}(z^p/z)^{e_p}\qquad (z\ne0).
$$

The first identity follows from $T+2=(w+1)^2/w$ and $(w+1)^{p-1}=1/w$. The second uses $N-p=e_p(p-1)$. The Chinese remainder theorem permits independent choices at all primes.

**Two Euler equations.** Take $x=T$ for the subgroup of order $m$, omitting orders $1,2,3,4,6$. Their eight elements are precisely the ones giving $x=2,-2,-1,0,1$. There are $(m-8)/2$ remaining traces. The signs at $x+2,x-2$ are respectively positive and negative since $2m\mid p+1$. The discriminant has negative Jacobi symbol and both Euler congruences hold. Fermat's congruence follows from Korselt's criterion. In the quotient by $L^2-xL+1$ the root satisfies $L^{N+1}=1$ since $m\mid N+1$.

**Two Parameter equations.** In the same subgroup omit orders $1,2,3,4$, leaving $(m-6)/2$ traces. For any unit $a$ set $b=a^2/(T+2)$. Then $a^2-b,a^2-2b$ are units because $T\ne-1,0$. The discriminant $a^2-4b=a^2(T-2)/(T+2)$ is nonsquare, giving the negative Jacobi and Euler values. For a root $Z$ of $Z^2-aZ+b$, the ratio $Z^p/Z$ has trace $T$, so its order divides $m\mid e_p$. Thus $Z^{N+1}=b$ and $(2Z)^{N+1}=4b$ by Korselt's criterion.

**Shifted equations.** Put $h=c(c+1)$. For each chosen $\ell$ take the $(\ell-1)/2$ traces of order $\ell$. This number is odd. Every $T+2$ is a square and

$$
 \prod_T (2h+1-hT)=\prod_{\operatorname{ord}(w)=\ell}((c+1)-cw)=D_\ell .
$$

Pair inverses for the first equality and factor the difference of powers for the second. For each prime $q\mid D_\ell$ we have $p\equiv-1\bmod4q$, so $(q/p)=1$ by quadratic reciprocity. Since $D_\ell$ is odd its residue is a nonzero square. At least one denominator $2h+1-hT$ is therefore a square. For each $\ell$ retain such a trace, giving the nonzero square

$$
 Y(T)=\frac{T+2}{2h+1-hT}.
$$

The fractional transformation has nonzero determinant $(2c+1)^2$, so all retained squares are distinct. At most one is one. Take $t$ remaining values and a square root $x$ of each. Then $x^3-x$ is a unit and $x^2-4=x^2(2c+1)^2(T^2-4)/(T+2)^2$ is nonsquare. For a root $L$ of $L^2-xL+1$, the element $z=L+cx$ has norm $1+hx^2=(2c+1)^2/(2h+1-hT)$ and trace $(2c+1)x$. Hence $z^p/z$ has trace $T$ and order $\ell\mid e_p$, giving $z^{N+1}=1+hx^2$. The Fermat condition at $2x$ is automatic. Assemble the local lists in any order to obtain the required unit differences.

## A numerical example

For $N=460848109741111=967\cdot62791\cdot7589863$, direct calculation gives $u_p=v_p=8$ throughout. This example illustrates the exact counts outside the prescribed family.

| Conditions | One choice | Count |
|---|---|---|
| Two Euler equations, Fermat and Lucas | $x=8332188707703$ | 8 |
| Two Parameter at $a=2$ | $b=444183732325709$ | 8 |
| Shifted equations at $c=1$ | $x=376112899120799$, $y=98864809960684$ | 64 single values and 512 ordered separated pairs |

For the first two counts the available traces are the two square roots of two at each prime. For the third count one also tries zero. Exactly two of the three traces give nonzero squares different from one under $Y$. Thus each prime allows four single parameters or eight ordered pairs. No minimum for the composite modulus is asserted.
