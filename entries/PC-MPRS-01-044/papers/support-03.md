# Fixed powers of two as first parameters in the Two Parameter test

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-044](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-044) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

We count all second parameters in a quadratic congruence for any fixed unit as first parameter on an odd Carmichael modulus. This includes every nonnegative power of two. We identify precisely when unequal two-adic valuations preclude solutions and give a product formula in the other case.

## 1. Conditions

Under the heading Two Parameter test, [Paul Underwood](https://t5k.org/bios/page.php?id=181) takes $a=2^r$ for a nonsquare input. We allow any unit $a$ modulo an odd Carmichael number $N$. The other parameter $b\bmod N$ must satisfy

$$
b\not\equiv0,\qquad (a^2-b,N)=(a^2-2b,N)=1,\qquad
 D=a^2-4b,\qquad \left(\frac DN\right)=-1 ,
$$

$$
D^{(N-1)/2}\equiv-1,\qquad (2Z)^{N+1}=4b
 \quad\text{in }(\mathbb Z/N\mathbb Z)[Z]/(Z^2-aZ+b).
$$

Scalar congruences are modulo $N$. The Kronecker symbol here is the Jacobi symbol. The separate Double Parameter Test on the same page has different conditions.

## 2. Classification

For an odd Carmichael number $N$ put $s=v_2(N-1)$, $k=\omega(N)$ and

$$
e_p=(N-p)/(p-1),\quad u_p=(e_p,p+1),\quad v_p=(N+1,p+1)
 \qquad(p\mid N).
$$

Korselt's criterion gives integrality and squarefreeness. At $p$ the half-exponent $(N-1)/2$ sends a unit to its Legendre symbol when $v_2(p-1)=s$, and to one otherwise. Call the valuations equal if $v_2(p-1)=s$ at every prime. This forces $k$ odd by multiplication modulo $2^{s+1}$. In that case a global Euler–Jacobi congruence for a unit holds precisely when all local Legendre symbols agree, since their product is the common sign.

The negative Euler value for $D$ forces equal valuations and $(D/p)=-1$ at every $p\mid N$. Thus $b$ is automatically a unit since $p\mid b$ would give $D\equiv a^2\bmod p$. The quadratic is irreducible at every prime. The negative Jacobi sign follows from the odd number of factors.

The cyclic group $U_p$ of elements of norm one in $\mathbb F_{p^2}^\times$ has order $p+1$. For $w\in U_p$ with $w\ne\pm1$, its trace $T=w+w^{-1}$ has nonsquare discriminant $T^2-4$ because $w^p=w^{-1}\ne w$. Each trace determines the inverse pair. All identities in a monic quadratic quotient can be checked at every prime divisor of $N$, then at the conjugate roots if distinct.

In each field $Z^{p+1}=b$, and $2^{N-1}\equiv1\bmod N$. Hence the power equation reduces to $Z^{N+1}=b$. Put

$$
w=Z^p/Z,\qquad T=w+w^{-1}=a^2/b-2 .
$$

Then $w\in U_p$ and $Z^{N+1}=b w^{e_p}$, so the power condition is $w^{u_p}=1$. The roots are distinct with nonzero sum, excluding $w=\pm1$. The two gcd conditions exclude $T=-1,0$, hence orders three and four.

Conversely take any inverse pair in $U_p$ with order dividing $u_p$ outside $\{1,2,3,4\}$. With its trace $T$ set

$$
b=\frac{a^2}{T+2},\qquad D=a^2\frac{T-2}{T+2}.
$$

Now $D$ is nonsquare because $T^2-4$ is nonsquare and $a/(T+2)$ is a unit. The two gcd conditions hold. The ratio of the conjugate roots has trace $T$ and so lies in the chosen inverse pair. Thus every local condition holds. Distinct traces give distinct $b$. The Chinese remainder theorem yields the exact count for equal valuations,

$$
\prod_{p\mid N}\left(\tfrac12
  \sum_{\substack{d\mid u_p\\d\notin\{1,2,3,4\}}}\varphi(d)\right).
$$

Otherwise the count is zero. Changing the first parameter from $a$ to $a'$ scales every second parameter by $(a'/a)^2$. Order six is allowed when available.

## 3. Consequences

For every fixed positive multiple $m$ of twelve the included common modulus argument supplies at least $X^{1/168-\varepsilon}$ such moduli through $X$ for fixed $\varepsilon>0$ and sufficiently large $X$, with $m\mid u_p$ for all $p\mid N$. Removing orders one through four from the subgroup of order $m$ removes six elements. Hence there are at least $((m-6)/2)^k$ choices for each unit $a$, on the same moduli for every $a$.

For $N=460848109741111=967\cdot62791\cdot7589863$, all $u_p=8$. Each field contributes two traces of order eight, yielding eight values at $a=2$, including $444183732325709$. The included programs enumerate these values and independently check the congruences. For comparison, the specialization $P=2^k$, $Q=2^{2k-1}$ for $k\ge1$ in Corollary 1 of [Baillie, Fiori and Wagstaff](https://arxiv.org/pdf/2006.14425#page=18) would give $a^2-2b=0$ with $a=P$, $b=Q$ and is excluded here.
