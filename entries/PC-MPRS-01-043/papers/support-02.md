# Composite solutions to two Euler conditions and the Fermat and Lucas tests

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-043](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-043) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

For every Carmichael number coprime to thirty we count the parameter classes satisfying two Euler conditions and the stated Fermat and Lucas congruences. A common two-adic valuation is necessary. Within that case two products give the full count.

## 1. The four congruences

We take the conditions under the heading 5-Selfridge Fermat-Euler-Lucas Test in [Paul Underwood's PrimePages profile](https://t5k.org/bios/page.php?id=181). For $N>5$ coprime to 30, count $x\bmod N$ with

$$
(x^3-x,N)=1,\qquad \left(\frac{x^2-4}{N}\right)=-1,
$$

$$
(x\pm2)^{(N-1)/2}\equiv\left(\frac{x\pm2}{N}\right),\qquad
 x^{N-1}\equiv1,\qquad L^{N+1}=1 .
$$

The two signs are separate equations. Scalar congruences are modulo $N$ and the last equality is in $(\mathbb Z/N\mathbb Z)[L]/(L^2-xL+1)$. We count all classes satisfying these conditions without imposing an order of selection.

## 2. Complete count for Carmichael numbers

For an odd Carmichael number $N$ put $s=v_2(N-1)$, $k=\omega(N)$ and

$$
e_p=(N-p)/(p-1),\quad u_p=(e_p,p+1),\quad v_p=(N+1,p+1)
 \qquad(p\mid N).
$$

Korselt's criterion gives integrality and squarefreeness. At $p$ the half-exponent $(N-1)/2$ sends a unit to its Legendre symbol when $v_2(p-1)=s$, and to one otherwise. Call the valuations equal if $v_2(p-1)=s$ at every prime. This forces $k$ odd by multiplication modulo $2^{s+1}$. In that case a global Euler–Jacobi congruence for a unit holds precisely when all local Legendre symbols agree, since their product is the common sign.

The count is zero unless the valuations are equal. Indeed the two required Jacobi signs multiply to minus one, so one of the half-powers must give minus one at every prime. Assume equality henceforth.

The cyclic group $U_p$ of elements of norm one in $\mathbb F_{p^2}^\times$ has order $p+1$. For $w\in U_p$ with $w\ne\pm1$, its trace $T=w+w^{-1}$ has nonsquare discriminant $T^2-4$ because $w^p=w^{-1}\ne w$. Each trace determines the inverse pair. All identities in a monic quadratic quotient can be checked at every prime divisor of $N$, then at the conjugate roots if distinct.

A split polynomial would have distinct nonzero roots $L$ modulo $p$ and require $L^2=L^{N+1}=1$ at both. The product of the two roots is one, excluding this possibility. In the irreducible case the roots belong to $U_p$ and their common order divides $v_p$. Exclude orders $1,2,3,4,6$ since they give precisely the forbidden traces $2,-2,-1,0,1$. Conversely every remaining inverse pair gives a valid local Lucas trace and a nonsquare discriminant. Fermat's equation follows from Korselt's criterion.

For $x=L+L^{-1}$,

$$
\left(\frac{x+2}{p}\right)
 =\big((L+1)^2/L\big)^{(p-1)/2}=L^{-(p+1)/2},
$$

since $(L+1)^{p-1}=L^{-1}$. The character of $x-2$ has the opposite sign. For $d\mid v_p$ set $s_p(d)=1$ if $d\mid(p+1)/2$, and $-1$ otherwise. Define

$$
C_p(\sigma)=\tfrac12\sum_{\substack{d\mid v_p,\ d\notin\{1,2,3,4,6\}\\s_p(d)=\sigma}}\varphi(d).
$$

These are precisely the numbers of traces of each sign at $x+2$. The Chinese remainder theorem and the sign condition give the answer

$$
\prod_{p\mid N}C_p(1)+\prod_{p\mid N}C_p(-1).
$$

The Jacobi symbol of the discriminant is negative since $k$ is odd.

## 3. Consequences

Fix a positive integer $m$ divisible by twelve. The included common modulus argument supplies, for each fixed $\varepsilon>0$ and all large $X$, at least $X^{1/168-\varepsilon}$ such Carmichael numbers through $X$ with $N,p\equiv-1\bmod 2m$ for all $p\mid N$. At each prime use just the subgroup of order $m$. Exactly eight elements have one of the excluded orders. The remaining elements give $(m-8)/2$ traces of positive sign at $x+2$. Thus the total is at least $((m-8)/2)^k$.

For $N=460848109741111=967\cdot62791\cdot7589863$, every $v_p=8$ and every $p\equiv7\bmod16$. Only order eight remains, with two traces of negative sign at $x+2$ per prime. This gives eight solutions, including $x=8332188707703$. The local enumeration and direct matrix substitutions are included. This example illustrates the other sign in the formula.
