# Lifting Tang’s congruences for one-shell totally symmetric plane partitions

**Yang-Guang Yang** · [ORCID](https://orcid.org/0000-0001-9236-7544) · [PC-MPRS-01-208](https://github.com/yangyangguang1991-tech/mathematical-problems-and-related-studies-01/tree/v1.0.0/entries/PC-MPRS-01-208) · [Main paper](manuscript.pdf) · [Sources](../REFERENCES.md)

Let $f(m)$ count the 1-shell totally symmetric plane partitions of weight $m$. For every integer $\alpha\ge1$, set $E=2^{\alpha+1}$. For $n\ge0,\ 1\le i\le4$, we prove

$$
\begin{aligned}
 f(6\cdot 5^E n+5^E)&\equiv (1+2^{\alpha+1})f(6n+1)\pmod {2^{\alpha+2}},\\
 f(6\cdot 5^E n+(6i+5)5^{E-1})&\equiv0\pmod {2^{\alpha+2}}.
\end{aligned}
$$

These are the two assertions concerning $f$ in Donna Q. J. Dou's signed review of Dazhao Tang, *Congruence properties modulo powers of 2 for two partition functions*, JRMS 39 (2024), 171–185. The review says that Tang proves the cases $1\le\alpha\le7$ and conjectures all positive $\alpha$. [Dou, Zbl 1562.11167](https://api.zbmath.org/v1/document/7922355)

## Published identities

Write $F_d=\prod_{j\ge1}(1-q^{dj})$. By Hirschhorn–Sellers, for all $n\ge0$,

$$
 g(n)=f(6n+1),\qquad g(q)=\sum_{n\ge0}g(n)q^n=F_2^3/F_1^2.
$$

For a Laurent series with a finite principal part, set $A(\sum a_nq^n)=\sum a_{5n}q^n$, $B(U)=A(\xi U)$, $P=AB$, where

$$
 \xi=q^{-4}g(q)/g(q^{25}),\quad
 X=\frac{F_2^2 F_5^4}{F_1^4F_{10}^2},\quad
 H=\frac{X-1}{4}=\frac{qF_2F_{10}^3}{F_1^3 F_5}.
$$

The identities for $H$ follow from Shane Chern's (2.14)–(2.15). We have $H=q+3q^2+\cdots\in q\mathbb Z[[q]]$. Chern's Theorems 2.1–2.2 show that $A,B$ take $\mathbb Z[X]$ into itself, $A1=1$, and for $h\ge1$

$$
\begin{aligned}
\sum_{n\ge0}g\big(5^{2h}n+(5^{2h}-1)/6\big)q^n&=g(q)P^h1,\\
\sum_{n\ge0}g\big(5^{2h-1}n+(5^{2h}-1)/6\big)q^n&=g(q^5)B P^{h-1}1.
\end{aligned}
$$

Chern uses these exact identities for a family with moduli powers of 5. We use their 2-adic coefficient behavior here. [Hirschhorn–Sellers](https://www.d.umn.edu/~jsellers/1shellTSPP_arithmetic_properties_bullaustms_final.pdf) · [Chern, formulas (1.2)–(1.3), (2.14)–(2.15), (2.31)–(2.34)](https://arxiv.org/pdf/1802.04344)

## An integral module for both operators

Put $Y=X-1=4H,\ e_j=(Y/2)^j=(2H)^j$, and $L=\bigoplus_{j\ge0}\mathbb Z_2e_j$. For $C=A$ or $B$, Chern's integrality gives $C(Y^j)=\sum_i c_{j,i}Y^i$ with $c_{j,i}\in\mathbb Z$. The Fourier coefficients of $C(Y^j)$ are in $4^j\mathbb Z$: multiplication by the integral Laurent series $\xi$ preserves divisibility and $A$ extracts coefficients. The series $H$ has integral compositional inverse, since its linear coefficient is 1. Passing to the parameter $H$ gives $4^i c_{j,i}\in4^j\mathbb Z$. The matrix entry from $e_j$ to $e_i$ is $2^{i-j}c_{j,i}$, divisible by $2^{|j-i|}$. In particular, both maps preserve $L$ and are diagonal modulo 2.

We determine their diagonal entries $d_j^C=[Y^j]C(Y^j)\pmod2$. The common recurrence of Chern's Theorem 2.1 gives the polynomial of the five conjugates $Z=X(\zeta^k q^{1/5})$, with coefficients in $\mathbb Z[X]$. Modulo 2 it reads

$$
 Z^5+(X+X^3+X^5)Z^4+(X^2+X^4)Z^3+(X+X^3)Z^2+X^2Z+X=0 .
$$

Putting $Z=1+V,\ X=1+Y$, the least total degree in the translated polynomial is five, and the part of total degree five is

$$
 V^5+YV^4+Y^2V^3+Y^3V^2+Y^4V+Y^5.
$$

Indeed the other monomials, all with coefficient 1 in characteristic 2, are $V^2Y^4,\ V^3Y^4,\ V^4Y^2,\ V^4Y^3,\ V^4Y^4,\ V^4Y^5$. Multiply the conjugate equation by $V^{j-5}$ for $j\ge5$, take the trace, including the conjugate of $\xi$ in the trace for $B$, and select $Y^j$. For $k<j$, the degree of the first possible term of $C(Y^k)$ modulo 2 is at least $k$, by $4^i c_{k,i}\in 4^k\mathbb Z$. Thus only the degree-five part contributes. The normalized trace divides by 5, a unit modulo 2. We obtain

$$
 d_j^C=d_{j-1}^C+d_{j-2}^C+d_{j-3}^C+d_{j-4}^C+d_{j-5}^C\quad\text{in }\mathbb F_2 .
$$

For $j=0,1,2,3,4$, both $A$ and $B$ have diagonal entries $1,1,1,1,1$. These five values can be checked from the polynomials (2.1)–(2.10) in Chern. To verify with smaller integers, read $d_j^C=[H^j]C(H^j)$ in the parameter $H$. Modulo 2 one needs only the first 25 coefficients of $H$ and $q^4\xi$, since the largest original Fourier index requested is $5\cdot4+4$. The accompanying script computes this initial list directly from the products. The recurrence now gives $A\equiv B\equiv I\pmod{2L}$ on the entire module. In particular $P=AB=I+2D$ for an integral endomorphism $D$.

## The initial computation and lifting

By the even extraction formula with $h=2$,

$$
 P^2 1=
 \left(\sum_{n\ge0}g(625n+104)q^n\right)/g(q).
$$

The constant, linear and quadratic coefficients of this quotient modulo 256 are $77,168,88$. The corresponding coefficients in $1,H,H^2$ are $77,168,96$, because $H=q+3q^2+\cdots$. In $e_0,e_1,e_2$ these are $5,4,0$ modulo 8. For $j\ge3$ the $e_j$ coefficient is automatically divisible by $2^j$, since $P^2 1\in\mathbb Z[Y]$. Thus

$$
 (P^2-5I)1\equiv4e_1\pmod{8L}.
$$

The three coefficients use only $g(0),g(1),g(2),g(104),g(729),g(1354)$ and finite integer products. The largest required product factor has degree 1354.

Since $P^2=(I+2D)^2\equiv I\pmod{4L}$, for every $j\ge1$ the integral operator

$$
 \big(P^{2^j}+5^{\,2^{j-1}}I\big)/2
$$

is the identity modulo $2L$. Factoring the difference of successive squares and starting with $(P^2-5I)1$ consequently gives for all $\alpha\ge1$

$$
 (P^{2^\alpha}-s_\alpha I)1
 \equiv 2^{\alpha+1}e_1\pmod {2^{\alpha+2}L},
 \qquad s_\alpha=5^{\,2^{\alpha-1}}\equiv 1+2^{\alpha+1}\pmod {2^{\alpha+2}}.
$$

The scalar congruence follows by successive squaring from $5=1+4$. As $e_1=2H$ has even Fourier coefficients, evaluation in $\mathbb Z_2[[q]]$ eliminates the remaining term $2^{\alpha+1}e_1$ at this precision.

For the odd extraction, put $h=2^\alpha$, $w=BP^{h-1}1-s_\alpha1\in L$. Then $Aw=(P^h-s_\alpha I)1$. Since $A\equiv I\pmod{2L}$, the inclusion $Aw\in 2^rL$ implies $w\in2^rL$ by successive divisions by 2. After these $r=\alpha+1$ divisions by 2, reduction modulo $2L$ gives $w/2^r\equiv(Aw)/2^r\equiv e_1\pmod{2L}$. Therefore $w\equiv0\pmod{2^{\alpha+2}}$ as a Fourier series. This argument uses only finite polynomials in $L$.

Inserting these two conclusions in Chern's even and odd extractions yields $g(q)s_\alpha$ and $g(q^5)s_\alpha$, respectively, at the desired precision. In the latter, the coefficients at $5n+i,\ 1\le i\le4$, vanish. Returning to $f(6n+1)=g(n)$ gives both displayed congruences, including the factor $(6i+5)5^{E-1}$.

The calculations for the initial diagonals and the lifting vector can be repeated with the [standard-library script for the quintic expansion](../rechecks/quintic.py). They certify finitely many integer coefficients used in the uniform proof.
